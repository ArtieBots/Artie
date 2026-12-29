"""Generate timeline.html and timeline.svg: the research findings plotted against developmental age.

Run from anywhere after editing the findings:

    python docs/requirements/research/make_timeline.py

It reads auditory.md, visual.md and motor.md in this folder, places each finding's **Age** field on
one axis - postmenstrual age (PMA) in weeks, where full-term birth is 40 weeks - and writes a
self-contained, interactive timeline.html next to them, plus a static timeline.svg of the same chart
for the README. Only the standard library is used.

With --check it writes nothing, and exits with an error if either file is out of date (CI runs this).

A file with many findings can group them under headline findings. A group is a "## " section with a
**Headline** field, and its findings are the "### F-" sections inside it. The timeline then plots one row
for the group, spanning the ages of all its findings, instead of one row for each. A finding that isn't in
a group ("## F-") gets a row of its own.

An Age field it cannot place is reported, and the finding is left off the timeline until either the
Age field is made more specific or an entry is added to OVERRIDES below.
"""
import html
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
FILES = {"auditory.md": "Auditory", "visual.md": "Visual", "motor.md": "Motor"}
GITHUB = "https://github.com/ArtieBots/Artie/blob/main/docs/requirements/research/"

BIRTH = 40.0              # weeks PMA at full-term birth
DAYS_PER_WEEK = 7.0
WEEKS_PER_MONTH = 30.44 / 7.0

# Findings whose Age field is too vague to parse, with the span to plot (weeks PMA) and why.
OVERRIDES = {
    "F-M1": (7.0, 40.0, "fetal movements from 7 weeks' gestation onward, through pregnancy"),
    "F-M2": (32.0, 40.0, "preterm infants studied from 32.1 to 39.6 weeks PMA (Vice and Gewolb)"),
    "F-M3": (24.0, 35.0, "two fetuses scanned between 24 and 35 weeks' gestation (Reissland et al.)"),
    "F-M8": (14.0, BIRTH + 4 * WEEKS_PER_MONTH, "planning seen in fetuses from 14 weeks, absent at birth, reemerging at about 4 months"),
    "F-M10": (BIRTH, BIRTH + 2 * WEEKS_PER_MONTH, "stepping reflex in newborns, fading by about 2 months"),
    "F-M19": (BIRTH, BIRTH + 4.0, "term and preterm infants; exact ages not in the abstract, so placed in the first four weeks (Koenig et al.)"),
    "F-M26": (32.0, 40.0, "preterm infants; exact ages not in the abstract, so placed from 32 to 40 weeks PMA (Mathew)"),
    "F-M27": (32.0, 40.0, "preterm infants; exact ages not in the abstract, so placed from 32 to 40 weeks PMA (Lau et al.)"),
    "F-M29": (32.0, 40.0, "preterm infants; exact ages not in the abstract, so placed from 32 to 40 weeks PMA (Pickler et al.)"),
    "F-M30": (28.0, 40.0, "preterm infants of 28 to 37 weeks' gestation, followed up to term age (Hanlon et al.)"),
}


def slug(heading):
    """The anchor GitHub gives a Markdown heading."""
    h = re.sub(r"[^\w\- ]", "", heading.strip().lower())
    return h.replace(" ", "-")


def postnatal(value, unit):
    unit = unit.lower()
    if unit.startswith("hour"):
        return BIRTH + value / 24.0 / DAYS_PER_WEEK
    if unit.startswith("day"):
        return BIRTH + value / DAYS_PER_WEEK
    if unit.startswith("week"):
        return BIRTH + value
    if unit.startswith("month"):
        return BIRTH + value * WEEKS_PER_MONTH
    raise ValueError(unit)


def parse_age(text):
    """Return (start, end) in weeks PMA for an Age field, or None if it cannot be placed."""
    t = text.lower()
    # Fetal ages given in weeks of gestation or post-menstruation: already PMA.
    m = re.search(r"(\d+(?:\.\d+)?)\s*(?:-|to)\s*(\d+(?:\.\d+)?)\s*weeks?'?\s*(?:gestation|post-?menstruation|pma)", t)
    if m:
        return float(m.group(1)), float(m.group(2))
    m = re.search(r"(\d+(?:\.\d+)?)\s*weeks?'?\s*(?:gestation|post-?menstruation|pma)", t)
    if m:
        w = float(m.group(1))
        return w, w
    # Postnatal ranges and points: "0-5 months", "2-5 days", "12-103 hours", "3 months".
    m = re.search(r"(\d+(?:\.\d+)?)\s*-\s*(\d+(?:\.\d+)?)\s*(hours?|days?|weeks?|months?)", t)
    if m:
        return postnatal(float(m.group(1)), m.group(3)), postnatal(float(m.group(2)), m.group(3))
    m = re.search(r"(?:mean (?:age )?)?(\d+(?:\.\d+)?)\s*(hours?|days?|weeks?|months?)", t)
    if m and not t.startswith(("newborn", "neonate")) or (m and "mean" not in t and re.match(r"\s*(around|about)?\s*\d", t)):
        v = postnatal(float(m.group(1)), m.group(2))
        return v, v
    # Plain words. Newborn: the first week; neonate: the first four weeks.
    if t.startswith("newborn"):
        mm = re.search(r"\((?:mean (?:age )?)?(\d+(?:\.\d+)?)\s*-?\s*(\d+(?:\.\d+)?)?\s*(hours?|days?)", t)
        if mm:
            a = postnatal(float(mm.group(1)), mm.group(3))
            b = postnatal(float(mm.group(2)), mm.group(3)) if mm.group(2) else a
            return a, b
        return BIRTH, BIRTH + 1.0
    if t.startswith("neonate"):
        return BIRTH, BIRTH + 4.0
    return None


def field(section, name):
    return (re.search(rf"- \*\*{name}:\*\* (.*)", section) or [None, ""])[1].strip()


def plain(text):
    """Markdown to plain text: drop the citation keys, link targets and italics."""
    text = re.sub(r"\s*\(`[^`]+`\)", "", text)
    text = re.sub(r"\[([^\]]+)\]\((?:[^()\s]|\([^()\s]*\))+\)", r"\1", text)
    return re.sub(r"\*([^*]+)\*", r"\1", text)


def read_finding(section, fname, modality):
    """One finding's section as (row, problem); the row is None if its age cannot be placed."""
    head = re.match(r"#+ ((F-[A-Z]+\d+): (.*))", section)
    fid, title = head.group(2), head.group(3).strip()
    age = field(section, "Age")
    if fid in OVERRIDES:
        start, end, why = OVERRIDES[fid]
        placement = f"Plotted as {why}."
    else:
        span = parse_age(age)
        if span is None:
            return None, f"{fid}: cannot place Age '{age}' (add it to OVERRIDES or make the Age field specific)"
        start, end = span
        placement = ""
    return {
        "label": f"{fid}  {title}", "heading": f"{fid}: {title}", "modality": modality,
        "start": round(min(start, end), 3), "end": round(max(start, end), 3),
        "age": age, "finding": plain(field(section, "Finding")),
        "source": plain(field(section, "Source"))[:300],
        "placement": placement, "members": [],
        "url": GITHUB + fname + "#" + slug(head.group(1)),
    }, None


def read_group(section, fname, modality):
    """A headline finding's section as (row, problems). Its span is that of the findings in it."""
    title = re.match(r"## (.*)", section).group(1).strip()
    members, problems = [], []
    for sub in re.split(r"(?m)^(?=### F-)", section)[1:]:
        row, problem = read_finding(sub, fname, modality)
        members.append(row) if row else problems.append(problem)
    if not members:
        return None, problems + [f"{fname}: '{title}' has a Headline but no findings that can be placed"]
    start, end = min(m["start"] for m in members), max(m["end"] for m in members)
    n = len(members)
    return {
        "label": title, "heading": title, "modality": modality, "start": start, "end": end,
        "age": age_label(start) if start == end else f"{age_label(start)} to {age_label(end)}",
        "finding": plain(field(section, "Headline")), "source": "",
        "placement": f"The span of {n} finding{'s' if n > 1 else ''}. Ages in weeks (wk) are postmenstrual.",
        "members": [m["heading"] for m in members],
        "url": GITHUB + fname + "#" + slug(title),
    }, problems


def rows():
    """One row for each headline finding, and for each finding outside a group, in file order."""
    out, problems = [], []
    for fname, modality in FILES.items():
        text = (HERE / fname).read_text(encoding="utf-8")
        for section in re.split(r"(?m)^(?=## )", text)[1:]:
            if section.startswith("## F-"):
                row, problem = read_finding(section, fname, modality)
                found = [problem] if problem else []
            elif field(section, "Headline"):
                row, found = read_group(section, fname, modality)
            else:
                # Overview papers and other notes. A finding here would be left off without a word, and
                # only findings have a "Reproduced when".
                row, found = None, [
                    f"{fid}: it is in a section with no Headline field, so it is not on the timeline"
                    for fid in re.findall(r"(?ms)^### (F-[A-Z]+\d+):(?:(?!^### ).)*?^- \*\*Reproduced when:", section)]
            problems += found
            if row:
                out.append(row)
    return out, problems


def count(items):
    """How many findings the rows cover."""
    return sum(len(d["members"]) or 1 for d in items)


PAGE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Findings Timeline</title>
<!-- Generated by make_timeline.py from the research requirements. Do not edit by hand. -->
<style>
:root {
  --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --grid: #e6e8eb; --birth: #cf222e;
  --panel: #f6f8fa; --border: #d1d9e0;
  --auditory: #0969da; --visual: #8250df; --motor: #1a7f37;
}
@media (prefers-color-scheme: dark) {
  :root {
    --bg: #0d1117; --fg: #e6edf3; --muted: #9198a1; --grid: #262c36; --birth: #ff7b72;
    --panel: #151b23; --border: #3d444d;
    --auditory: #4493f8; --visual: #ab7df8; --motor: #3fb950;
  }
}
* { box-sizing: border-box; }
body { margin: 0; padding: 16px; background: var(--bg); color: var(--fg);
       font: 14px/1.45 -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; }
h1 { font-size: 20px; margin: 0 0 4px; }
p.lede { margin: 0 0 12px; color: var(--muted); max-width: 70ch; }
.controls { display: flex; flex-wrap: wrap; gap: 8px 16px; align-items: center; margin-bottom: 8px; }
.controls fieldset { border: 1px solid var(--border); border-radius: 6px; padding: 4px 10px; margin: 0; }
.controls legend { font-size: 12px; color: var(--muted); padding: 0 4px; }
.controls label { margin-right: 10px; white-space: nowrap; cursor: pointer; }
button { font: inherit; color: var(--fg); background: var(--panel); border: 1px solid var(--border);
         border-radius: 6px; padding: 3px 10px; cursor: pointer; margin: 2px 4px 2px 0; }
button[aria-pressed="true"] { border-color: var(--fg); font-weight: 600; }
.swatch { display: inline-block; width: 10px; height: 10px; border-radius: 2px; margin-right: 4px; vertical-align: -1px; }
#chart { width: 100%; overflow: hidden; border: 1px solid var(--border); border-radius: 6px; background: var(--bg); }
svg { display: block; width: 100%; touch-action: pan-y; }
.row-label { font-size: 12px; fill: var(--fg); cursor: pointer; }
.row-label:hover { text-decoration: underline; }
.tick { font-size: 11px; fill: var(--muted); }
.mark { cursor: pointer; }
.mark:focus { outline: none; stroke: var(--fg); stroke-width: 2; }
#tip { position: fixed; pointer-events: none; max-width: 360px; padding: 8px 10px; border-radius: 6px;
       background: var(--panel); border: 1px solid var(--border); box-shadow: 0 4px 14px rgba(0,0,0,.15);
       font-size: 13px; display: none; z-index: 10; }
#tip b { display: block; margin-bottom: 2px; }
#tip .meta { color: var(--muted); font-size: 12px; margin-top: 4px; }
.note { color: var(--muted); font-size: 12px; margin-top: 8px; }
</style>
</head>
<body>
<h1>Findings Timeline</h1>
<p class="lede">The <a href="__README__">research requirements</a> plotted at the developmental ages they describe. Related findings
share a row, under their headline finding, which spans all of their ages. The axis is
postmenstrual age: weeks of gestation before birth, then days and months after a full-term birth at 40 weeks.
Hover a row for details; click it to open it. To zoom, use the span buttons, or hold Ctrl (Cmd on a Mac) and
scroll over the chart, or pinch on a trackpad; drag to pan.</p>
<div class="controls">
  <fieldset><legend>Modality</legend>__MODALITIES__</fieldset>
  <fieldset><legend>Span</legend>
    <button data-span="all" aria-pressed="true">Everything</button>
    <button data-span="fetal">Before birth</button>
    <button data-span="birth">Around birth</button>
    <button data-span="infant">First 6 months</button>
  </fieldset>
</div>
<div id="chart"><svg id="svg" role="img" aria-label="Timeline of research findings by developmental age"></svg></div>
<p class="note">__COUNT__ findings, in __ROWS__ rows. Spans for findings with vague ages are explained in their details. Generated from the findings
files by <code>make_timeline.py</code>; regenerate it after editing them.</p>
<div id="tip" role="tooltip"></div>
<script>
const DATA = __DATA__;
const BIRTH = 40, WPM = 30.44 / 7;
const COLORS = { Auditory: "var(--auditory)", Visual: "var(--visual)", Motor: "var(--motor)" };
const SPANS = { all: [4, BIRTH + 6.5 * WPM], fetal: [4, BIRTH + 0.5], birth: [BIRTH - 1, BIRTH + 4.5], infant: [BIRTH - 0.5, BIRTH + 6.5 * WPM] };
const svg = document.getElementById("svg"), tip = document.getElementById("tip");
const NS = "http://www.w3.org/2000/svg";
let domain = SPANS.all.slice();
const shown = new Set(Object.keys(COLORS));
const LABEL_W = 230, ROW_H = 22, TOP = 30, BOTTOM = 34, RIGHT = 16;

function el(tag, attrs, parent) {
  const e = document.createElementNS(NS, tag);
  for (const k in attrs) e.setAttribute(k, attrs[k]);
  if (parent) parent.appendChild(e);
  return e;
}
function ageLabel(w) {
  if (w < BIRTH - 0.01) return Math.round(w) + " wk";
  const d = (w - BIRTH) * 7;
  if (d < 0.5) return "birth";
  if (d < 28) return Math.round(d) + " d";
  return (+(d / 30.44).toFixed(1)) + " mo";
}
function ticks(lo, hi) {
  const out = [];
  const width = hi - lo;
  if (lo < BIRTH) {
    const step = width > 20 ? 4 : width > 6 ? 1 : 0.5;
    for (let w = Math.ceil(lo / step) * step; w < Math.min(hi, BIRTH) - 0.01; w += step) out.push(w);
  }
  if (hi >= BIRTH) out.push(BIRTH);
  if (hi > BIRTH) {
    const days = (hi - BIRTH) * 7;
    let marks;
    if (days <= 10) marks = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10].map(d => BIRTH + d / 7);
    else if (days <= 40) marks = [3, 7, 14, 21, 28].map(d => BIRTH + d / 7);
    else marks = [1, 2, 3, 4, 5, 6, 7, 8].map(m => BIRTH + m * WPM);
    marks.filter(w => w > lo && w < hi).forEach(w => out.push(w));
  }
  return out;
}
function render() {
  const rows = DATA.filter(d => shown.has(d.modality));
  const W = svg.clientWidth || 900;
  const H = TOP + rows.length * ROW_H + BOTTOM;
  svg.setAttribute("viewBox", `0 0 ${W} ${H}`);
  svg.setAttribute("height", H);
  svg.innerHTML = "";
  const x0 = LABEL_W, x1 = W - RIGHT;
  const [lo, hi] = domain;
  const X = w => x0 + (w - lo) / (hi - lo) * (x1 - x0);
  const defs = el("defs", {}, svg);
  const clip = el("clipPath", { id: "plot" }, defs);
  el("rect", { x: x0, y: 0, width: x1 - x0, height: H }, clip);

  const grid = el("g", { "clip-path": "url(#plot)" }, svg);
  for (const w of ticks(lo, hi)) {
    const x = X(w);
    el("line", { x1: x, x2: x, y1: TOP - 6, y2: H - BOTTOM + 4, stroke: w === BIRTH ? "var(--birth)" : "var(--grid)", "stroke-width": w === BIRTH ? 1.5 : 1 }, grid);
    const t = el("text", { x, y: H - BOTTOM + 18, "text-anchor": "middle", class: "tick" }, svg);
    t.textContent = ageLabel(w);
  }
  if (lo < BIRTH && hi > BIRTH) {
    const t = el("text", { x: X(BIRTH), y: TOP - 12, "text-anchor": "middle", class: "tick", fill: "var(--birth)" }, svg);
    t.textContent = "full-term birth";
  }
  // Label the gestation side only where it will not collide with the birth label.
  if (lo >= BIRTH || X(BIRTH) - x0 > 150) {
    const lab1 = el("text", { x: x0, y: TOP - 12, class: "tick" }, svg);
    lab1.textContent = lo < BIRTH ? "gestation →" : "after birth →";
  }

  rows.forEach((d, i) => {
    const y = TOP + i * ROW_H + ROW_H / 2;
    const label = el("text", { x: 8, y: y + 4, class: "row-label" }, svg);
    label.textContent = d.label.slice(0, 34) + (d.label.length > 34 ? "…" : "");
    label.addEventListener("click", () => window.open(d.url, "_blank", "noopener"));
    el("rect", { x: 4, y: y - 5, width: 4, height: 10, rx: 1, fill: COLORS[d.modality] }, svg);
    const xa = X(d.start), xb = X(d.end);
    const g = el("g", { "clip-path": "url(#plot)" }, svg);
    let mark;
    if (xb - xa < 6) {
      mark = el("circle", { cx: (xa + xb) / 2, cy: y, r: 5.5, fill: COLORS[d.modality], class: "mark", tabindex: 0 }, g);
    } else {
      mark = el("rect", { x: xa, y: y - 6, width: xb - xa, height: 12, rx: 6, fill: COLORS[d.modality], "fill-opacity": 0.85, class: "mark", tabindex: 0 }, g);
    }
    mark.setAttribute("aria-label", `${d.heading}. Age: ${d.age}`);
    const show = ev => {
      tip.innerHTML = `<b>${esc(d.heading)}</b>${esc(d.finding)}<div class="meta">Age: ${esc(d.age)}` +
        (d.placement ? `<br>${esc(d.placement)}` : "") + (d.source ? `<br>${esc(d.source)}` : "") +
        d.members.map(m => `<br>${esc(m)}`).join("") + `</div>`;
      tip.style.display = "block";
      place(ev);
    };
    mark.addEventListener("mouseenter", show);
    mark.addEventListener("mousemove", place);
    mark.addEventListener("mouseleave", () => tip.style.display = "none");
    mark.addEventListener("focus", ev => { show({ clientX: mark.getBoundingClientRect().right, clientY: mark.getBoundingClientRect().top }); });
    mark.addEventListener("blur", () => tip.style.display = "none");
    mark.addEventListener("click", () => window.open(d.url, "_blank", "noopener"));
    mark.addEventListener("keydown", ev => { if (ev.key === "Enter") window.open(d.url, "_blank", "noopener"); });
  });
}
function esc(s) { return String(s).replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c])); }
function place(ev) {
  const pad = 14, r = tip.getBoundingClientRect();
  let left = ev.clientX + pad, top = ev.clientY + pad;
  if (left + r.width > window.innerWidth - 8) left = ev.clientX - r.width - pad;
  if (top + r.height > window.innerHeight - 8) top = ev.clientY - r.height - pad;
  tip.style.left = Math.max(8, left) + "px";
  tip.style.top = Math.max(8, top) + "px";
}
function setSpan(name) {
  domain = SPANS[name].slice();
  document.querySelectorAll("button[data-span]").forEach(b => b.setAttribute("aria-pressed", b.dataset.span === name));
  render();
}
document.querySelectorAll("button[data-span]").forEach(b => b.addEventListener("click", () => setSpan(b.dataset.span)));
document.querySelectorAll("input[data-modality]").forEach(c => c.addEventListener("change", () => {
  c.checked ? shown.add(c.dataset.modality) : shown.delete(c.dataset.modality);
  render();
}));
const LIMIT = [2, BIRTH + 12 * WPM];
function plotX(ev) { const r = svg.getBoundingClientRect(); return { x: ev.clientX - r.left, w: r.width }; }
svg.addEventListener("wheel", ev => {
  // Zoom only with Ctrl (or Cmd) held - which is also what a trackpad pinch sends - so that an
  // ordinary scroll over the chart still scrolls the page.
  if (!ev.ctrlKey && !ev.metaKey) return;
  const { x, w } = plotX(ev);
  if (x < LABEL_W) return;
  ev.preventDefault();
  const [lo, hi] = domain;
  const at = lo + (x - LABEL_W) / (w - LABEL_W - RIGHT) * (hi - lo);
  const k = ev.deltaY > 0 ? 1.2 : 1 / 1.2;
  let nlo = at - (at - lo) * k, nhi = at + (hi - at) * k;
  if (nhi - nlo < 0.3) return;
  domain = [Math.max(LIMIT[0], nlo), Math.min(LIMIT[1], nhi)];
  document.querySelectorAll("button[data-span]").forEach(b => b.setAttribute("aria-pressed", "false"));
  render();
}, { passive: false });
let drag = null;
svg.addEventListener("pointerdown", ev => { const { x } = plotX(ev); if (x >= LABEL_W) drag = { x: ev.clientX, domain: domain.slice() }; });
window.addEventListener("pointermove", ev => {
  if (!drag) return;
  const { w } = plotX(ev);
  const [lo, hi] = drag.domain;
  const shift = (ev.clientX - drag.x) / (w - LABEL_W - RIGHT) * (hi - lo);
  domain = [lo - shift, hi - shift];
  render();
});
window.addEventListener("pointerup", () => drag = null);
window.addEventListener("resize", render);
render();
</script>
</body>
</html>
"""


def age_label(w):
    """Tick label for an age in weeks PMA (same rules as the page's ageLabel)."""
    if w < BIRTH - 0.01:
        return f"{round(w)} wk"
    d = (w - BIRTH) * 7
    if d < 0.5:
        return "birth"
    if d < 28:
        return f"{round(d)} d"
    return f"{float(f'{d / 30.44:.1f}'):g} mo"


def static_svg(items):
    """A static SVG of the page's default "Everything" view, for embedding in the README."""
    lo, hi = 4.0, BIRTH + 6.5 * WEEKS_PER_MONTH
    W, LABEL_W, ROW_H, TOP, BOTTOM, RIGHT = 900, 230, 22, 52, 34, 16
    H = TOP + len(items) * ROW_H + BOTTOM
    x0, x1 = LABEL_W, W - RIGHT
    X = lambda w: round(x0 + (w - lo) / (hi - lo) * (x1 - x0), 2)
    ticks = [float(w) for w in range(4, int(BIRTH), 4)] + [BIRTH]
    ticks += [BIRTH + m * WEEKS_PER_MONTH for m in range(1, 7)]
    esc = lambda s: html.escape(s, quote=True)
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
        'role="img" aria-label="Timeline of research findings by developmental age">',
        "<!-- Generated by make_timeline.py from the research requirements. Do not edit by hand. -->",
        "<style>",
        "svg { --fg: #1f2328; --muted: #59636e; --grid: #e6e8eb; --birth: #cf222e;"
        " --auditory: #0969da; --visual: #8250df; --motor: #1a7f37; }",
        "@media (prefers-color-scheme: dark) { svg { --fg: #e6edf3; --muted: #9198a1; --grid: #262c36;"
        " --birth: #ff7b72; --auditory: #4493f8; --visual: #ab7df8; --motor: #3fb950; } }",
        "text { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif; }",
        ".label { font-size: 12px; fill: var(--fg); } .tick { font-size: 11px; fill: var(--muted); }",
        "</style>",
    ]
    # Legend.
    lx = 8
    for m in FILES.values():
        out.append(f'<rect x="{lx}" y="9" width="10" height="10" rx="2" fill="var(--{m.lower()})"/>'
                   f'<text x="{lx + 15}" y="18" class="label">{m}</text>')
        lx += 15 + 8 * len(m) + 18
    # Grid and axis labels.
    for w in ticks:
        x = X(w)
        stroke, width = ("var(--birth)", 1.5) if w == BIRTH else ("var(--grid)", 1)
        out.append(f'<line x1="{x}" x2="{x}" y1="{TOP - 6}" y2="{H - BOTTOM + 4}" stroke="{stroke}" stroke-width="{width}"/>')
        out.append(f'<text x="{x}" y="{H - BOTTOM + 18}" text-anchor="middle" class="tick">{age_label(w)}</text>')
    out.append(f'<text x="{X(BIRTH)}" y="{TOP - 12}" text-anchor="middle" class="tick" style="fill: var(--birth)">full-term birth</text>')
    out.append(f'<text x="{x0}" y="{TOP - 12}" class="tick">gestation →</text>')
    # The rows.
    for i, d in enumerate(items):
        y = TOP + i * ROW_H + ROW_H / 2
        color = f"var(--{d['modality'].lower()})"
        label = d["label"][:34] + ("…" if len(d["label"]) > 34 else "")
        out.append(f'<rect x="4" y="{y - 5}" width="4" height="10" rx="1" fill="{color}"/>'
                   f'<text x="12" y="{y + 4}" class="label">{esc(label)}</text>')
        xa, xb = X(d["start"]), X(d["end"])
        title = f"<title>{esc(d['heading'])}. Age: {esc(d['age'])}</title>"
        if xb - xa < 6:
            out.append(f'<circle cx="{round((xa + xb) / 2, 2)}" cy="{y}" r="5.5" fill="{color}">{title}</circle>')
        else:
            out.append(f'<rect x="{xa}" y="{y - 6}" width="{round(xb - xa, 2)}" height="12" rx="6" '
                       f'fill="{color}" fill-opacity="0.85">{title}</rect>')
    out.append("</svg>")
    return "\n".join(out) + "\n"


def main():
    check = "--check" in sys.argv[1:]
    items, problems = rows()
    for p in problems:
        print("WARNING:", p, file=sys.stderr)
    modalities = "".join(
        f'<label><input type="checkbox" data-modality="{m}" checked> '
        f'<span class="swatch" style="background:var(--{m.lower()})"></span>{m}</label>'
        for m in FILES.values())
    page = (PAGE.replace("__DATA__", json.dumps(items, ensure_ascii=False))
                .replace("__MODALITIES__", modalities)
                .replace("__COUNT__", str(count(items)))
                .replace("__ROWS__", str(len(items)))
                .replace("__README__", html.escape(GITHUB + "README.md")))
    outputs = {"timeline.html": page, "timeline.svg": static_svg(items)}
    if check:
        # For CI: fail if the committed files are not what the findings generate.
        stale = [name for name, text in outputs.items()
                 if not (HERE / name).exists() or (HERE / name).read_text(encoding="utf-8") != text]
        if stale:
            print(f"Out of date: {', '.join(stale)}. Run: python docs/requirements/research/make_timeline.py",
                  file=sys.stderr)
            return 1
        print(f"timeline.html and timeline.svg are up to date ({count(items)} findings in {len(items)} rows).")
        return 1 if problems else 0
    for name, text in outputs.items():
        (HERE / name).write_text(text, encoding="utf-8", newline="\n")
    print(f"Wrote timeline.html and timeline.svg with {count(items)} findings in {len(items)} rows ({len(problems)} problems).")
    for d in items:
        print(f"  {d['label'][:34]:34s} {d['start']:6.2f}-{d['end']:6.2f} wk PMA  <- {d['age']}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
