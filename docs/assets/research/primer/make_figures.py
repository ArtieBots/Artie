"""Generate the figures for docs/research/primer-cells-to-fields.md.

Every figure here is either a schematic or a simulation with made-up parameters. None reproduces a
figure or data from a published paper. Run from anywhere:

    python docs/assets/research/primer/make_figures.py

Requires numpy, matplotlib and pillow (for the GIF).
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib import animation  # noqa: E402
from matplotlib.patches import Circle, Ellipse, FancyBboxPatch, Rectangle  # noqa: E402

OUT = Path(__file__).resolve().parent
RNG = np.random.default_rng(1)

plt.rcParams.update({
    "font.size": 11,
    "svg.fonttype": "path",
    "axes.spines.top": False,
    "axes.spines.right": False,
})

BLUE = "#3b6fb6"
RED = "#c8443c"
YELLOW = "#e3b23c"
GREY = "#8a8a8a"
GREEN = "#4a9a5b"
PURPLE = "#7b5ea7"
ORANGE = "#e07b39"
TEAL = "#2a9d8f"
INK = "#222222"


def save(fig, name):
    fig.savefig(OUT / name, bbox_inches="tight")
    plt.close(fig)
    print("wrote", name)


def blank_axes(ax):
    ax.set_axis_off()
    ax.set_aspect("equal")


# ---------------------------------------------------------------------------------------------
# Part 1
# ---------------------------------------------------------------------------------------------

def french_flag():
    x = np.linspace(0, 1, 400)
    c = np.exp(-x / 0.3)
    t1, t2 = np.exp(-(1 / 3) / 0.3), np.exp(-(2 / 3) / 0.3)

    fig, (ax, ax2) = plt.subplots(2, 1, figsize=(8, 4.6), height_ratios=[3, 1], sharex=True)
    ax.plot(x, c, color=INK, lw=2)
    for t, lab in [(t1, "threshold 1"), (t2, "threshold 2")]:
        ax.axhline(t, color=GREY, ls="--", lw=1)
        ax.text(1.0, t + 0.02, lab, ha="right", va="bottom", color=GREY, fontsize=9)
    ax.axvspan(0, 1 / 3, color=BLUE, alpha=0.15)
    ax.axvspan(2 / 3, 1, color=RED, alpha=0.15)
    ax.text(1 / 6, 0.92, "above threshold 1:\nfate A", ha="center", va="top", fontsize=9)
    ax.text(0.5, 0.92, "between thresholds:\nfate B", ha="center", va="top", fontsize=9)
    ax.text(5 / 6, 0.92, "below threshold 2:\nfate C", ha="center", va="top", fontsize=9)
    ax.set_ylabel("morphogen\nconcentration")
    ax.set_ylim(0, 1.05)
    ax.annotate("source", xy=(0, 1.0), xytext=(0.06, 0.55), fontsize=9,
                arrowprops=dict(arrowstyle="->", color=INK))

    n = 24
    for i in range(n):
        cx = (i + 0.5) / n
        colour = BLUE if cx < 1 / 3 else ("white" if cx < 2 / 3 else RED)
        ax2.plot(cx, 0.5, "o", ms=13, mfc=colour, mec=INK, mew=1)
    ax2.set_ylim(0, 1)
    ax2.set_yticks([])
    ax2.spines["left"].set_visible(False)
    ax2.set_xlabel("distance from the source (a line of cells)")
    ax2.set_xticks([])
    ax.set_title("Positional information: one gradient, two thresholds, three fates (schematic)", fontsize=11)
    save(fig, "french-flag.svg")


def turing_gif():
    """Activator-inhibitor (FitzHugh-Nagumo type) reaction-diffusion, from a nearly uniform start."""
    a, b, tau, k = 2.8e-4, 5e-3, 0.1, -0.005
    size = 100
    dx = 2.0 / size
    dt = 0.001
    steps = 15000
    u0 = np.cbrt(k)  # the uniform steady state: u = v and u^3 = k
    U = u0 + 0.05 * RNG.standard_normal((size, size))
    V = u0 + 0.05 * RNG.standard_normal((size, size))

    def lap(Z):
        return (Z[:-2, 1:-1] + Z[1:-1, :-2] - 4 * Z[1:-1, 1:-1] + Z[1:-1, 2:] + Z[2:, 1:-1]) / dx ** 2

    frames = [U.copy()]
    for i in range(steps):
        dU, dV = lap(U), lap(V)
        Uc, Vc = U[1:-1, 1:-1], V[1:-1, 1:-1]
        U[1:-1, 1:-1], V[1:-1, 1:-1] = (Uc + dt * (a * dU + Uc - Uc ** 3 - Vc + k),
                                        Vc + dt * (b * dV + Uc - Vc) / tau)
        for Z in (U, V):  # no-flux boundaries
            Z[0, :], Z[-1, :], Z[:, 0], Z[:, -1] = Z[1, :], Z[-2, :], Z[:, 1], Z[:, -2]
        if (i + 1) % 500 == 0:
            frames.append(U.copy())

    fig, ax = plt.subplots(figsize=(3.6, 3.9))
    ax.set_axis_off()
    im = ax.imshow(frames[0], cmap="magma", vmin=-1, vmax=1, interpolation="bilinear")
    title = ax.set_title("", fontsize=9)

    def draw(j):
        f = frames[min(j, len(frames) - 1)]
        im.set_data(f)
        title.set_text(f"activator concentration (simulated)\nstep {min(j, len(frames) - 1) * 500}")
        return im, title

    hold = 8  # pause on the final pattern before looping
    anim = animation.FuncAnimation(fig, draw, frames=len(frames) + hold, interval=120)
    anim.save(OUT / "turing-pattern.gif", writer=animation.PillowWriter(fps=5), dpi=60)
    plt.close(fig)
    print("wrote turing-pattern.gif; final spread", float(frames[-1].std()))


# Colours for the early embryo. Ectoderm, mesoderm and endoderm keep BLUE, RED and YELLOW, as in the other
# figures; the populations that come before them get colours of their own.
EARLY = "#b8acd9"      # blastomeres of the first few days
TROPHO = "#c98b5a"     # trophoblast (future placenta)
EPI = TEAL             # epiblast: makes the whole embryo
HYPO = "#9c9455"       # hypoblast: lines the yolk sac
AMNION_FLUID = "#e3eef9"
YOLK_FLUID = "#fbf1cc"
UTERUS = "#f3d3d3"
UTERUS_EDGE = "#c98d8d"
BLOOD = "#b02a2a"
ZONA = "#d4d4d4"


def _cell(ax, x, y, r, fc, lw=0.6, z=3):
    ax.add_patch(Circle((x, y), r, fc=fc, ec=INK, lw=lw, zorder=z))


def _label(ax, text, xy, xytext, fs=8.5, ha="left", va="center"):
    ax.annotate(text, xy=xy, xytext=xytext, fontsize=fs, ha=ha, va=va, zorder=10,
                arrowprops=dict(arrowstyle="-", color=INK, lw=0.7, shrinkA=0, shrinkB=1))


def _cell_row(ax, x0, x1, y, w, h, fc, gap=0.0):
    """A row of rectangular cells from x0 to x1, bottom edge at y."""
    n = int(round((x1 - x0) / w))
    for i in range(n):
        x = x0 + i * w
        if gap and abs(x + w / 2) < gap:
            continue
        ax.add_patch(FancyBboxPatch((x + 0.01, y), w - 0.02, h, boxstyle="round,pad=0,rounding_size=0.03",
                                    fc=fc, ec=INK, lw=0.5, zorder=3))


def _blastocyst(ax, cx, cy, R, rng, sorted_icm=False):
    ax.add_patch(Circle((cx, cy), R * 0.97, fc="#f7f7f7", ec="none", zorder=1))
    n = 22
    for k in range(n):
        a = 2 * np.pi * k / n
        ax.add_patch(Ellipse((cx + R * np.cos(a), cy + R * np.sin(a)), 2 * np.pi * R / n * 0.95, 0.12,
                             angle=np.degrees(a) + 90, fc=TROPHO, ec=INK, lw=0.5, zorder=3))
    # inner cell mass, packed against the inside of the trophoblast at the top
    pts = [(-0.3, 0.62), (-0.1, 0.66), (0.1, 0.66), (0.3, 0.62),
           (-0.2, 0.44), (0.0, 0.46), (0.2, 0.44)]
    if sorted_icm:
        cols = [EPI] * 4 + [HYPO] * 3
    else:
        cols = [EPI, HYPO, EPI, EPI, EPI, HYPO, HYPO]
        rng.shuffle(cols)
    for (px, py), c in zip(pts, cols):
        _cell(ax, cx + px * R / 0.9, cy + py * R / 0.9, 0.1 * R / 0.9, c)


def zygote_to_embryo():
    rng = np.random.default_rng(3)
    fig = plt.figure(figsize=(14, 15))
    rows = fig.subfigures(4, 1, height_ratios=[0.8, 1.0, 1.0, 1.05], hspace=0.0)
    row_titles = [
        "Week 1: cleavage. The cells divide without growing, while the ball drifts down the oviduct "
        "to the uterus (about 0.1 mm across)",
        "Week 2: implantation. The ball burrows into the lining of the uterus. Inside it, the inner cell mass "
        "becomes a flat disc of two layers",
        "Week 3: gastrulation. Epiblast cells pour through a groove (the primitive streak), and the disc "
        "becomes three layers",
        "Weeks 3-4: neurulation and folding. The neural plate rolls up into a tube, while the whole disc curls "
        "into a tube-shaped body:\nectoderm outside, endoderm (the gut) inside",
    ]
    for sf, t, top in zip(rows, row_titles, (0.78, 0.82, 0.8, 0.8)):
        sf.suptitle(t, fontsize=11, x=0.01, y=0.99, ha="left", va="top", weight="bold")
        sf.subplots_adjust(top=top, bottom=0.03, left=0.01, right=0.99, wspace=0.08)

    # ---- Row 1: cleavage ----------------------------------------------------------------------------------
    axs = rows[0].subplots(1, 5)
    titles = ["Zygote\nday 0-1", "2 cells\nday 1-2", "4 cells\nday 2", "Morula (16+ cells)\nday 3-4",
              "Blastocyst\nday 5"]
    for ax, t in zip(axs, titles):
        blank_axes(ax)
        ax.set_title(t, fontsize=10)
        ax.set_xlim(-1.5, 1.5)
        ax.set_ylim(-1.75, 1.6)
    for ax in axs[:4]:
        ax.add_patch(Circle((0, 0), 1.0, fc="none", ec=ZONA, lw=7, zorder=2))
    _cell(axs[0], 0, 0, 0.86, EARLY)
    for px in (-0.22, 0.22):
        axs[0].add_patch(Circle((px, 0.02), 0.17, fc="white", ec=INK, lw=0.6, zorder=4))
    _label(axs[0], "two sets of chromosomes,\none from each parent", (0.22, 0.1), (-1.2, -1.45), fs=8)
    for px in (-0.44, 0.44):
        _cell(axs[1], px, 0, 0.42, EARLY)
    for px, py in [(-0.4, 0.38), (0.4, 0.38), (-0.4, -0.38), (0.4, -0.38)]:
        _cell(axs[2], px, py, 0.37, EARLY)
    _label(axs[2], "zona pellucida (a protective\nshell, shed on day 5-6)", (-0.7, -0.72), (-1.25, -1.45), fs=8)
    hx = [(i * 0.34 + (j % 2) * 0.17, j * 0.29) for i in range(-3, 4) for j in range(-3, 4)]
    for px, py in hx:
        if px * px + py * py < 0.62 ** 2:
            _cell(axs[3], px, py, 0.17, EARLY)
    ax = axs[4]
    _blastocyst(ax, 0, 0, 0.92, rng)
    _label(ax, "trophoblast:\nbecomes the placenta", (-0.85, -0.35), (-1.3, -1.45), fs=8)
    _label(ax, "inner cell mass: future\nepiblast and hypoblast\ncells, still mixed", (0.2, 0.72),
           (0.45, 1.1), fs=8, va="bottom")
    ax.text(0, -0.1, "fluid", fontsize=8, ha="center", color=GREY)
    ax.set_ylim(-1.75, 1.6)
    ax.set_xlim(-1.3, 1.7)

    # ---- Row 2: implantation ------------------------------------------------------------------------------
    axs = rows[1].subplots(1, 3, gridspec_kw=dict(width_ratios=[1.0, 1.55, 1.25]))
    for ax in axs:
        blank_axes(ax)
    # (a) hatched blastocyst attaching
    ax = axs[0]
    ax.set_title("Hatches and attaches\nday 6-7", fontsize=10)
    ax.add_patch(Rectangle((-1.5, 0.62), 3.0, 0.9, fc=UTERUS, ec="none", zorder=0))
    ax.plot([-1.5, 1.5], [0.62, 0.62], color=UTERUS_EDGE, lw=1.5)
    for gx in (-1.15, -0.75, 0.75, 1.15):
        ax.plot([gx, gx], [0.62, 1.4], color=UTERUS_EDGE, lw=3, alpha=0.6)
    _blastocyst(ax, 0, -0.32, 0.9, rng, sorted_icm=True)
    ax.add_patch(Ellipse((0, 0.66), 0.8, 0.42, fc=TROPHO, ec=INK, lw=0.6, zorder=4, alpha=0.95))
    ax.text(0, 1.2, "lining of the uterus", ha="center", fontsize=8.5)
    _label(ax, "trophoblast\ninvades\nthe lining", (0.35, 0.7), (0.95, 0.15), fs=8)
    _label(ax, "epiblast", (-0.28, 0.3), (-1.45, 0.25), fs=8)
    _label(ax, "hypoblast", (-0.2, 0.08), (-1.45, -0.15), fs=8)
    ax.text(0, -1.45, "uterine cavity", ha="center", fontsize=8.5, color=GREY)
    ax.set_xlim(-1.5, 1.5)
    ax.set_ylim(-1.6, 1.45)
    # (b) embedded, day ~12
    ax = axs[1]
    ax.set_title("Embedded in the lining\nday ~12", fontsize=10)
    ax.add_patch(Rectangle((-1.4, -1.05), 2.8, 2.5, fc=UTERUS, ec="none", zorder=0))
    ax.plot([-1.4, 1.4], [-1.05, -1.05], color=UTERUS_EDGE, lw=1.5)
    ax.text(0, -1.3, "uterine cavity", ha="center", fontsize=8.5, color=GREY)
    ax.add_patch(Circle((0, 0.1), 0.92, fc=TROPHO, ec=INK, lw=0.6, zorder=1))
    ax.add_patch(Circle((0, 0.1), 0.72, fc="#fafafa", ec=INK, lw=0.6, zorder=1))
    for k in range(14):
        a = 2 * np.pi * (k + 0.5) / 14
        ax.add_patch(Ellipse((0.82 * np.cos(a), 0.1 + 0.82 * np.sin(a)), 0.16, 0.08, angle=np.degrees(a) + 90,
                             fc=BLOOD, ec="none", zorder=2))
    ax.add_patch(Rectangle((-0.07, 0.6), 0.14, 0.2, fc=TROPHO, ec=INK, lw=0.5, zorder=2))  # connecting stalk
    dy = 0.3
    ax.add_patch(matplotlib.patches.Wedge((0, dy + 0.045), 0.42, 0, 180, fc=AMNION_FLUID, ec=EPI, lw=1, zorder=3))
    ax.add_patch(Ellipse((0, dy - 0.27), 0.72, 0.54, fc=YOLK_FLUID, ec=HYPO, lw=1.2, zorder=3))
    ax.add_patch(Rectangle((-0.42, dy + 0.0), 0.84, 0.045, fc=EPI, ec=INK, lw=0.4, zorder=4))
    ax.add_patch(Rectangle((-0.42, dy - 0.04), 0.84, 0.04, fc=HYPO, ec=INK, lw=0.4, zorder=4))
    ax.add_patch(Rectangle((-0.5, dy - 0.13), 1.0, 0.33, fc="none", ec=INK, lw=1, ls="--", zorder=5))
    _label(ax, "lining of the uterus", (-0.95, 0.95), (-1.15, 1.25), fs=8.5, ha="right")
    _label(ax, "trophoblast: becomes\nthe placenta", (-0.85, 0.3), (-1.15, 0.45), fs=8.5, ha="right")
    _label(ax, "maternal blood seeping\ninto the trophoblast", (-0.58, -0.42), (-1.15, -0.4), fs=8.5, ha="right")
    _label(ax, "amniotic cavity", (-0.2, 0.55), (-1.15, 0.95), fs=8.5, ha="right")
    _label(ax, "yolk sac", (-0.25, -0.2), (-1.15, -0.05), fs=8.5, ha="right")
    ax.set_xlim(-2.5, 1.45)
    ax.set_ylim(-1.45, 1.45)
    zoom_from = ax
    # (c) close-up of the bilaminar disc
    ax = axs[2]
    ax.set_title("Close-up of the embryo itself: two layers of cells\nwhere two fluid-filled sacs meet",
                 fontsize=10)
    ax.add_patch(Rectangle((-1.5, 0.15), 3.0, 0.85, fc=AMNION_FLUID, ec="none", zorder=0))
    ax.add_patch(Rectangle((-1.5, -1.0), 3.0, 0.63, fc=YOLK_FLUID, ec="none", zorder=0))
    _cell_row(ax, -1.5, 1.5, -0.2, 0.15, 0.35, EPI)
    _cell_row(ax, -1.5, 1.5, -0.37, 0.15, 0.17, HYPO)
    ax.text(0, 0.62, "amniotic cavity", ha="center", fontsize=9)
    ax.text(0, -0.72, "yolk sac", ha="center", fontsize=9)
    _label(ax, "epiblast: will make\nthe entire embryo", (1.45, -0.02), (1.65, 0.3), fs=8.5)
    _label(ax, "hypoblast: lines the\nyolk sac, not part of\nthe embryo proper", (1.45, -0.29), (1.65, -0.5),
           fs=8.5)
    ax.set_xlim(-1.55, 2.9)
    ax.set_ylim(-1.05, 1.05)
    for side in (1, -1):
        rows[1].add_artist(matplotlib.patches.ConnectionPatch(
            xyA=(0.5, dy + 0.035 + 0.165 * side), coordsA="data", axesA=zoom_from,
            xyB=(-1.5, 0.0 + 0.45 * side), coordsB="data", axesB=axs[2], color=INK, lw=0.8, ls="--"))

    # ---- Row 3: gastrulation ------------------------------------------------------------------------------
    axs = rows[2].subplots(1, 3, gridspec_kw=dict(width_ratios=[0.9, 1.6, 1.25]))
    for ax in axs:
        blank_axes(ax)
    # (a) disc from above
    ax = axs[0]
    ax.set_title("From above, day ~15: the streak\nfixes head-tail and left-right", fontsize=10)
    t = np.linspace(0, 2 * np.pi, 200)
    ax.fill(0.75 * np.cos(t) * (1 + 0.15 * np.sin(t)), 1.05 * np.sin(t), fc=EPI, ec=INK, lw=0.8, alpha=0.85)
    ax.plot([0, 0], [-0.98, 0.02], color="#145a52", lw=5, solid_capstyle="round")
    ax.add_patch(Circle((0, 0.08), 0.09, fc="#145a52", ec=INK, lw=0.6, zorder=4))
    for s in (-1, 1):
        for yy in (-0.75, -0.35):
            ax.annotate("", xy=(s * 0.12, yy), xytext=(s * 0.55, yy + 0.1),
                        arrowprops=dict(arrowstyle="->", color="white", lw=1.4))
    ax.plot([-0.95, 0.95], [-0.55, -0.55], color=INK, lw=1, ls="--")
    ax.text(0.97, -0.55, "section\nat right", fontsize=8, va="center")
    ax.text(0, 1.18, "head end", ha="center", fontsize=8.5)
    ax.text(0, -1.3, "tail end", ha="center", fontsize=8.5)
    ax.text(-1.05, 0.3, "left", ha="center", fontsize=8.5)
    ax.text(1.05, 0.3, "right", ha="center", fontsize=8.5)
    _label(ax, "primitive\nstreak", (0.02, -0.25), (-1.35, -1.0), fs=8)
    _label(ax, "node", (0.07, 0.12), (0.5, 0.75), fs=8)
    ax.set_xlim(-1.4, 1.4)
    ax.set_ylim(-1.45, 1.35)
    # (b) cross-section through the streak
    ax = axs[1]
    ax.set_title("Cross-section through the streak", fontsize=10)
    ax.add_patch(Rectangle((-2, 0.6), 4, 0.5, fc=AMNION_FLUID, ec="none", zorder=0))
    ax.add_patch(Rectangle((-2, -1.05), 4, 0.55, fc=YOLK_FLUID, ec="none", zorder=0))
    _cell_row(ax, -2.0, 2.0, 0.25, 0.2, 0.35, EPI, gap=0.21)
    # cells on their way through the groove, changing colour as they go
    for (px, py, c) in [(-0.12, 0.32, EPI), (0.12, 0.3, EPI), (0.0, 0.12, "#7c8f7f")]:
        ax.add_patch(Ellipse((px, py), 0.14, 0.26, fc=c, ec=INK, lw=0.5, zorder=3))
    for k, px in enumerate(np.arange(-1.35, 1.36, 0.24)):
        if abs(px) < 0.1:
            continue
        ax.add_patch(Ellipse((px, -0.04 + 0.05 * ((k % 2) - 0.5)), 0.2, 0.13, fc=RED, ec=INK, lw=0.5, zorder=3))
    for s in (-1, 1):
        ax.annotate("", xy=(s * 1.6, 0.06), xytext=(s * 0.2, 0.06),
                    arrowprops=dict(arrowstyle="->", color=INK, lw=1.2))
    for px in np.arange(-1.0, 1.01, 0.2):
        ax.add_patch(Rectangle((px - 0.09, -0.42), 0.18, 0.18, fc=YELLOW, ec=INK, lw=0.5, zorder=3))
    for px in list(np.arange(-1.95, -1.1, 0.2)) + list(np.arange(1.2, 1.96, 0.2)):
        ax.add_patch(Rectangle((px - 0.09, -0.42), 0.18, 0.18, fc=HYPO, ec=INK, lw=0.5, zorder=3))
    for s in (-1, 1):
        ax.annotate("", xy=(s * 1.75, -0.6), xytext=(s * 1.2, -0.6),
                    arrowprops=dict(arrowstyle="->", color=HYPO, lw=1.6))
    ax.annotate("", xy=(0, 0.24), xytext=(0, 0.66), arrowprops=dict(arrowstyle="->", color=INK, lw=1.4))
    num = dict(fontsize=8.5, va="center", bbox=dict(boxstyle="circle,pad=0.15", fc="white", ec=INK, lw=0.7))
    ax.text(-1.9, 0.85, "1", **num)
    ax.text(-1.75, 0.85, "Cells that stay in the top layer become ectoderm", fontsize=8.5, va="center")
    ax.text(-1.9, -1.2, "2", **num)
    ax.text(-1.75, -1.2, "The first cells through push the hypoblast aside and become endoderm",
            fontsize=8.5, va="center")
    ax.text(-1.9, -1.38, "3", **num)
    ax.text(-1.75, -1.38, "Later cells spread out between the layers and become mesoderm",
            fontsize=8.5, va="center")
    ax.text(1.75, 0.72, "1", **num)
    ax.text(1.75, -0.12, "3", **num)
    ax.text(0.0, -0.62, "2", ha="center", **num)
    ax.text(0.08, 0.64, "streak", fontsize=8, va="bottom")
    ax.set_xlim(-2.0, 2.0)
    ax.set_ylim(-1.5, 1.1)
    # (c) three layers
    ax = axs[2]
    ax.set_title("Three layers, day ~17\n(all three came from the epiblast)", fontsize=10)
    ax.add_patch(Rectangle((-1.5, 0.45), 3, 0.55, fc=AMNION_FLUID, ec="none", zorder=0))
    ax.add_patch(Rectangle((-1.5, -1.0), 3, 0.5, fc=YOLK_FLUID, ec="none", zorder=0))
    _cell_row(ax, -1.5, 1.5, 0.15, 0.15, 0.3, BLUE)
    for k, px in enumerate(np.arange(-1.42, 1.43, 0.2)):
        if abs(px) < 0.2:
            continue
        ax.add_patch(Ellipse((px, -0.07 + 0.05 * ((k % 2) - 0.5)), 0.18, 0.12, fc=RED, ec=INK, lw=0.5, zorder=3))
    ax.add_patch(Circle((0, -0.08), 0.12, fc=GREY, ec=INK, lw=0.6, zorder=3))
    _cell_row(ax, -1.5, 1.5, -0.47, 0.15, 0.15, YELLOW)
    ax.text(0, 0.72, "amniotic cavity", ha="center", fontsize=9)
    ax.text(-0.8, -0.78, "yolk sac", ha="center", fontsize=9)
    _label(ax, "ectoderm", (1.45, 0.3), (1.65, 0.38), fs=8.5)
    _label(ax, "mesoderm", (1.4, -0.07), (1.65, -0.02), fs=8.5)
    _label(ax, "endoderm", (1.45, -0.4), (1.65, -0.42), fs=8.5)
    _label(ax, "notochord: a rod of\nmesoderm along\nthe midline", (0.08, -0.17), (0.3, -0.78), fs=8)
    ax.set_xlim(-1.55, 2.6)
    ax.set_ylim(-1.05, 1.05)

    # ---- Row 4: neurulation and folding -------------------------------------------------------------------
    axs = rows[3].subplots(1, 4, gridspec_kw=dict(width_ratios=[1.05, 1.15, 1.1, 1.0]))
    for ax in axs:
        blank_axes(ax)
    # (a) neural plate
    ax = axs[0]
    ax.set_title("Neural plate, day ~19:\nthe ectoderm over the notochord\nthickens", fontsize=10)
    ax.add_patch(Rectangle((-1.5, 0.5), 3, 0.5, fc=AMNION_FLUID, ec="none", zorder=0))
    ax.add_patch(Rectangle((-1.5, -1.0), 3, 0.5, fc=YOLK_FLUID, ec="none", zorder=0))
    for px in np.arange(-1.5, 1.49, 0.15):
        neural = abs(px + 0.075) < 0.5
        h = 0.42 if neural else 0.3
        ax.add_patch(FancyBboxPatch((px + 0.01, 0.15), 0.13, h, boxstyle="round,pad=0,rounding_size=0.03",
                                    fc=PURPLE if neural else BLUE, ec=INK, lw=0.5, zorder=3))
    for k, px in enumerate(np.arange(-1.42, 1.43, 0.2)):
        if abs(px) < 0.2:
            continue
        ax.add_patch(Ellipse((px, -0.07 + 0.05 * ((k % 2) - 0.5)), 0.18, 0.12, fc=RED, ec=INK, lw=0.5, zorder=3))
    ax.add_patch(Circle((0, -0.08), 0.12, fc=GREY, ec=INK, lw=0.6, zorder=3))
    _cell_row(ax, -1.5, 1.5, -0.47, 0.15, 0.15, YELLOW)
    _label(ax, "neural plate", (0.3, 0.5), (0.55, 0.8), fs=8.5)
    ax.set_xlim(-1.55, 1.55)
    ax.set_ylim(-1.05, 1.05)
    # (b) folds rising, disc curling
    ax = axs[1]
    ax.set_title("Day ~22: the neural folds rise\nand the edges of the disc\ncurl down and under", fontsize=10)
    x = np.linspace(-1.45, 1.45, 300)

    def f(x):
        return -0.32 * x ** 2 + 0.25

    ax.fill_between(x, f(x), 1.2, color=AMNION_FLUID, zorder=0)
    ax.fill_between(np.linspace(-1.0, 1.0, 100), -1.15, f(np.linspace(-1.0, 1.0, 100)) - 0.4, color=YOLK_FLUID,
                    zorder=0)
    R = 0.42
    th = np.linspace(-2.1, 2.1, 100)
    gx, gy = R * np.sin(th), f(0) - 0.06 + R - R * np.cos(th)
    side = np.abs(x) > abs(gx[-1])
    for s in (-1, 1):
        m = side & (np.sign(x) == s)
        ax.plot(np.r_[s * abs(gx[-1]), x[m]] if s > 0 else np.r_[x[m], s * abs(gx[-1])],
                np.r_[gy[-1], f(x[m])] if s > 0 else np.r_[f(x[m]), gy[-1]], color=BLUE, lw=6,
                solid_capstyle="round", zorder=3)
        ax.plot(s * abs(gx[-1]), gy[-1] + 0.03, "o", color=GREEN, ms=8, mec=INK, mew=0.5, zorder=5)
    ax.plot(gx, gy, color=PURPLE, lw=8, solid_capstyle="round", zorder=4)
    ax.plot(x, f(x) - 0.2, color=RED, lw=9, alpha=0.85, zorder=2)
    ax.add_patch(Circle((0, f(0) - 0.24), 0.1, fc=GREY, ec=INK, lw=0.6, zorder=4))
    ax.plot(x, f(x) - 0.38, color=YELLOW, lw=6, zorder=2)
    for s in (-1, 1):
        ax.annotate("", xy=(s * 1.2, -0.8), xytext=(s * 1.55, -0.3),
                    arrowprops=dict(arrowstyle="->", color=INK, lw=1.3, connectionstyle=f"arc3,rad={-0.4 * s}"))
    _label(ax, "neural crest", (0.37, 0.88), (0.65, 1.05), fs=8.5)
    ax.text(0, -0.95, "yolk sac", ha="center", fontsize=8.5)
    ax.set_xlim(-1.7, 1.7)
    ax.set_ylim(-1.15, 1.15)
    # (c) cross-section at day ~28
    ax = axs[2]
    ax.set_title("Cross-section, day ~28:\na tube within a tube", fontsize=10)
    ax.add_patch(Rectangle((-1.15, -1.25), 2.3, 2.5, fc=AMNION_FLUID, ec="none", zorder=0))
    ax.add_patch(Ellipse((0, 0), 2.1, 1.95, fc="#f6d9d6", ec="none", zorder=1))
    ax.add_patch(matplotlib.patches.Arc((0, 0), 2.1, 1.95, theta1=-72, theta2=252, color=BLUE, lw=6, zorder=3))
    ax.add_patch(Circle((0, 0.5), 0.27, fc=PURPLE, ec=INK, lw=0.6, zorder=3))
    ax.add_patch(Circle((0, 0.5), 0.07, fc="white", ec=INK, lw=0.5, zorder=4))
    ax.add_patch(Circle((0, 0.12), 0.08, fc=GREY, ec=INK, lw=0.6, zorder=3))
    for s in (-1, 1):
        ax.add_patch(Ellipse((s * 0.55, 0.38), 0.32, 0.46, fc=RED, ec=INK, lw=0.6, zorder=3))
        for yy in (0.72, 0.5, 0.2):
            ax.plot(s * (0.33 + 0.2 * (0.72 - yy)), yy, "o", color=GREEN, ms=5, mec=INK, mew=0.4, zorder=4)
    ax.add_patch(Circle((0, -0.35), 0.2, fc=YELLOW, ec=INK, lw=0.6, zorder=3))
    ax.add_patch(Circle((0, -0.35), 0.08, fc="white", ec=INK, lw=0.5, zorder=4))
    ax.add_patch(Rectangle((-0.07, -1.15), 0.14, 0.62, fc=YELLOW, ec=INK, lw=0.5, zorder=2))
    _label(ax, "skin (ectoderm)", (0.85, 0.6), (1.2, 0.95), fs=8)
    _label(ax, "neural tube", (0.2, 0.6), (1.2, 0.6), fs=8)
    _label(ax, "neural crest\ncells", (-0.4, 0.62), (-1.2, 0.95), fs=8, ha="right")
    _label(ax, "somites (mesoderm):\nmuscle, vertebrae", (-0.7, 0.3), (-1.2, 0.25), fs=8, ha="right")
    _label(ax, "notochord", (0.07, 0.12), (1.2, 0.15), fs=8)
    _label(ax, "gut (endoderm)", (0.18, -0.4), (1.2, -0.4), fs=8)
    _label(ax, "stalk to\nyolk sac", (-0.07, -1.0), (-1.2, -0.95), fs=8, ha="right")
    ax.set_xlim(-2.2, 2.2)
    ax.set_ylim(-1.25, 1.25)
    # (d) side view of the embryo
    ax = axs[3]
    ax.set_title("Side view, day ~28\n(about 4-5 mm long)", fontsize=10)
    ax.add_patch(Ellipse((0.05, 0), 2.8, 2.6, fc=AMNION_FLUID, ec="none", zorder=0))
    th = np.radians(np.linspace(70, 290, 200))
    w = np.interp(th, [th[0], th[-1]], [0.62, 0.08])
    outer, inner = 1.0 + w / 2, 1.0 - w / 2
    body_x = np.r_[outer * np.cos(th), (inner * np.cos(th))[::-1]]
    body_y = np.r_[outer * np.sin(th), (inner * np.sin(th))[::-1]]
    ax.add_patch(Circle((np.cos(th[0]), np.sin(th[0])), w[0] / 2, fc="#f6d9d6", ec=BLUE, lw=2.5, zorder=1))
    ax.fill(body_x, body_y, fc="#f6d9d6", ec="none", zorder=2)
    ax.plot(outer * np.cos(th), outer * np.sin(th), color=BLUE, lw=2.5, zorder=2)
    ax.plot(inner * np.cos(th), inner * np.sin(th), color=BLUE, lw=2.5, zorder=2)
    r_nt = outer - 0.07
    ax.plot(r_nt * np.cos(th), r_nt * np.sin(th), color=PURPLE, lw=3, zorder=3)
    for a in np.radians(np.arange(115, 265, 9)):
        wa = np.interp(a, [th[0], th[-1]], [0.62, 0.08])
        r = 1.0 + wa / 2 - 0.17
        ax.add_patch(Ellipse((r * np.cos(a), r * np.sin(a)), 0.07, 0.1, angle=np.degrees(a), fc=RED, ec="none",
                             zorder=3))
    m = (th > np.radians(95)) & (th < np.radians(265))
    r_gut = inner + 0.08
    ax.plot((r_gut * np.cos(th))[m], (r_gut * np.sin(th))[m], color=YELLOW, lw=3, zorder=3)
    ax.plot([-0.86, 0.05], [0, -0.05], color=YELLOW, lw=3, zorder=2)
    ax.add_patch(Circle((0.33, -0.05), 0.3, fc=YELLOW, ec=INK, lw=0.6, alpha=0.8, zorder=2))
    ax.plot([-1.75, -0.75], [0, 0], color=INK, lw=1, ls="--", zorder=4)
    ax.text(-1.75, -0.06, "section\nat left", fontsize=8, ha="left", va="top")
    _label(ax, "head", (np.cos(th[0]) + 0.1, np.sin(th[0]) + 0.25), (0.75, 1.3), fs=8.5)
    _label(ax, "tail", (np.cos(th[-1]), np.sin(th[-1]) - 0.05), (0.75, -1.3), fs=8.5)
    _label(ax, "yolk sac", (0.55, -0.2), (0.9, -0.6), fs=8.5)
    ax.set_xlim(-1.8, 1.5)
    ax.set_ylim(-1.5, 1.45)

    handles = [Rectangle((0, 0), 1, 1, fc=c, ec=INK, lw=0.5, label=l) for c, l in [
        (EARLY, "early cells (days 0-4)"), (TROPHO, "trophoblast (placenta)"), (EPI, "epiblast"),
        (HYPO, "hypoblast"), (BLUE, "ectoderm"), (PURPLE, "neural plate / tube"), (GREEN, "neural crest"),
        (RED, "mesoderm"), (GREY, "notochord"), (YELLOW, "endoderm")]]
    fig.legend(handles=handles, loc="lower center", ncol=10, frameon=False, fontsize=8.5,
               bbox_to_anchor=(0.5, -0.005), handlelength=1.2, columnspacing=1.0)
    save(fig, "zygote-to-embryo.svg")
    return fig


def germ_layers():
    fig, ax = plt.subplots(figsize=(9, 3.6))
    blank_axes(ax)
    layers = [("Ectoderm (outer)", BLUE, "Skin (epidermis), the whole nervous system,\nand the neural crest"),
              ("Mesoderm (middle)", RED, "Muscle, bone, heart, blood, kidneys,\nand the notochord"),
              ("Endoderm (inner)", YELLOW, "Lining of the gut and lungs, and the\nglands that come from them (liver, pancreas)")]
    for i, (name, col, derivs) in enumerate(layers):
        y = 2 - i * 1.0
        ax.add_patch(FancyBboxPatch((0, y), 4, 0.8, boxstyle="round,pad=0.02,rounding_size=0.3",
                                    fc=col, ec=INK, alpha=0.85))
        ax.text(2, y + 0.4, name, ha="center", va="center", color="white", fontsize=11, weight="bold")
        ax.annotate("", xy=(5.0, y + 0.4), xytext=(4.15, y + 0.4), arrowprops=dict(arrowstyle="->", color=INK))
        ax.text(5.15, y + 0.4, derivs, va="center", fontsize=10)
    ax.text(2, 3.05, "Embryonic disc after gastrulation,\nabout 3 weeks after fertilization", ha="center", fontsize=10)
    ax.text(7.5, 3.05, "What each layer becomes", ha="center", fontsize=10)
    ax.set_xlim(-0.2, 10.5)
    ax.set_ylim(-0.2, 3.5)
    ax.set_title("The three germ layers (schematic)", fontsize=11)
    save(fig, "germ-layers.svg")


def neural_induction():
    fig, ax = plt.subplots(figsize=(10, 4.2))
    blank_axes(ax)
    n = 16
    for i in range(n):
        neural = 5 <= i <= 10
        ax.add_patch(Rectangle((i, 0), 0.95, 0.9, fc=PURPLE if neural else BLUE, ec=INK, alpha=0.85))
    ax.text(8, 1.65, "BMP signalling is present across the whole ectoderm", ha="center", fontsize=10)
    for i in range(n):
        for dxp in (0.25, 0.7):
            blocked = 5 <= i <= 10
            ax.plot(i + dxp, 1.15, "o", ms=4, color=GREY if blocked else INK, alpha=0.35 if blocked else 1)
    ax.text(2.5, -0.45, "BMP received:\nbecomes epidermis (skin)", ha="center", va="top", fontsize=9.5)
    ax.text(13.5, -0.45, "BMP received:\nbecomes epidermis (skin)", ha="center", va="top", fontsize=9.5)
    ax.add_patch(Ellipse((8, -1.95), 6.4, 1.0, fc=RED, ec=INK, alpha=0.8))
    ax.text(8, -1.95, "dorsal mesoderm (the organizer)", ha="center", va="center", color="white", fontsize=9.5)
    for xx in (6.3, 8, 9.7):
        ax.annotate("", xy=(xx, -0.05), xytext=(xx, -1.4), arrowprops=dict(arrowstyle="->", color=RED, lw=1.8))
    ax.text(8, -0.75, "BMP blocked by noggin, chordin, follistatin:\nbecomes neural plate", ha="center",
            va="center", fontsize=9.5, bbox=dict(fc="white", ec="none", alpha=0.9))
    ax.set_xlim(-0.3, 16.3)
    ax.set_ylim(-2.5, 2.0)
    ax.set_title("Neural induction in the 'default model' (schematic; frog. Other signals also matter in mammals)",
                 fontsize=11)
    save(fig, "neural-induction.svg")


def neurulation():
    fig, axes = plt.subplots(1, 4, figsize=(13, 3.8))
    titles = ["1. Neural plate", "2. Neural folds rise", "3. Folds meet", "4. Tube closes, crest leaves"]
    radii = [None, 1.1, 0.55, 1 / np.pi]
    for ax, title, R in zip(axes, titles, radii):
        blank_axes(ax)
        ax.set_title(title, fontsize=10.5)
        ax.add_patch(Circle((0, -0.55), 0.22, fc=GREY, ec=INK))
        if R is None:
            xs, ys = np.linspace(-1, 1, 50), np.zeros(50)
        else:
            th = min(1.0 / R, np.pi)
            t = np.linspace(-th, th, 200)
            xs, ys = R * np.sin(t), R - R * np.cos(t)
        if title.startswith("4"):
            ax.plot(xs, ys, color=PURPLE, lw=9, solid_capstyle="round")
            ytop = 2 * R + 0.45
            ax.plot([-2.2, 2.2], [ytop, ytop], color=BLUE, lw=5, solid_capstyle="round")
            for s in (-1, 1):
                ax.plot(s * 0.55, ytop - 0.22, "o", color=GREEN, ms=9)
                ax.annotate("", xy=(s * 1.6, ytop - 0.75), xytext=(s * 0.7, ytop - 0.3),
                            arrowprops=dict(arrowstyle="->", color=GREEN, lw=1.6))
        else:
            ax.plot(xs, ys, color=PURPLE, lw=9, solid_capstyle="round")
            xe, ye = xs[-1], ys[-1]
            for s in (-1, 1):
                ax.plot([s * xe, s * 2.2], [ye, ye], color=BLUE, lw=5, solid_capstyle="round")
                ax.plot(s * xe, ye + 0.02, "o", color=GREEN, ms=9)
        ax.set_xlim(-2.3, 2.3)
        ax.set_ylim(-0.9, 1.6)
    handles = [plt.Line2D([], [], color=PURPLE, lw=6, label="neural plate / tube"),
               plt.Line2D([], [], color=BLUE, lw=4, label="surface ectoderm (future skin)"),
               plt.Line2D([], [], color=GREEN, marker="o", lw=0, ms=8, label="neural crest"),
               plt.Line2D([], [], color=GREY, marker="o", lw=0, ms=10, label="notochord")]
    fig.legend(handles=handles, loc="lower center", ncol=4, frameon=False, fontsize=9.5)
    fig.suptitle("Neurulation, in cross-section (schematic)", fontsize=11)
    fig.subplots_adjust(bottom=0.15)
    save(fig, "neurulation.svg")


def neural_tube_patterning():
    fig, (a, b) = plt.subplots(1, 2, figsize=(13, 4.8), width_ratios=[1, 2.1])
    blank_axes(a)
    blank_axes(b)

    # (a) cross-section
    bands = [("roof plate", "#bdbdbd"), ("sensory relay neurons", "#9fd3c7"),
             ("interneurons", "#cdb8e6"), ("motor neurons", "#f2b88a"), ("floor plate", "#bdbdbd")]
    heights = [0.35, 1.0, 1.0, 1.0, 0.35]
    y = 3.7
    for (name, col), h in zip(bands, heights):
        y -= h
        a.add_patch(Rectangle((0, y), 1.6, h, fc=col, ec="white"))
        a.text(1.75, y + h / 2, name, va="center", fontsize=9)
    a.add_patch(Ellipse((0.8, 1.85), 0.18, 2.6, fc="white", ec="none"))
    a.add_patch(Circle((0.8, -0.45), 0.25, fc=GREY, ec=INK))
    a.text(1.15, -0.45, "notochord", va="center", fontsize=9)
    grad = np.linspace(0, 1, 100).reshape(-1, 1)
    a.imshow(grad, extent=(-0.9, -0.6, 0, 3.7), origin="upper", cmap="Oranges", aspect="auto")
    a.imshow(grad, extent=(-0.45, -0.15, 0, 3.7), origin="lower", cmap="GnBu", aspect="auto")
    a.text(-0.75, -0.15, "Shh", ha="center", va="top", fontsize=9, rotation=90)
    a.text(-0.3, 3.85, "BMP\nWnt", ha="center", va="bottom", fontsize=9)
    a.set_xlim(-1.1, 4.2)
    a.set_ylim(-0.9, 4.5)
    a.set_title("(a) Cross-section: two opposing gradients\nmake stripes of neuron types", fontsize=10)

    # (b) side view
    b.add_patch(Ellipse((1.0, 1.0), 2.0, 1.7, fc="#cdb8e6", ec=INK))
    b.add_patch(Ellipse((2.75, 1.0), 1.3, 1.3, fc="#cdb8e6", ec=INK))
    x0, x1 = 3.4, 7.4
    b.add_patch(FancyBboxPatch((x0, 0.45), x1 - x0, 1.1, boxstyle="round,pad=0,rounding_size=0.2",
                               fc="#cdb8e6", ec=INK))
    seg = (x1 - x0) / 8
    for i in range(8):
        if i:
            b.plot([x0 + i * seg] * 2, [0.45, 1.55], color=INK, lw=0.8)
        b.text(x0 + (i + 0.5) * seg, 1.0, f"r{i + 1}", ha="center", va="center", fontsize=8.5)
    b.add_patch(Rectangle((x1, 0.72), 3.3, 0.56, fc="#cdb8e6", ec=INK))
    for xx, lab in [(1.0, "forebrain"), (2.75, "midbrain"), ((x0 + x1) / 2, "hindbrain (rhombomeres r1-r8)"),
                    (x1 + 1.65, "spinal cord")]:
        b.text(xx, -0.05, lab, ha="center", va="top", fontsize=9)

    def bracket(r_from, r_to, text, level):
        xa, xb = x0 + (r_from - 1) * seg + 0.05, x0 + r_to * seg - 0.05
        yb = 1.7 + level * 0.55
        b.plot([xa, xa, xb, xb], [yb - 0.08, yb, yb, yb - 0.08], color=INK, lw=1)
        b.text((xa + xb) / 2, yb + 0.06, text, ha="center", va="bottom", fontsize=8.5)

    bracket(2, 3, "V: jaw", 0)
    bracket(4, 4, "VII: face, lips", 1)
    bracket(7, 8, "XII: tongue;\nbreathing rhythm", 0)
    yb = -0.6
    xa, xb = x0 + seg + 0.05, x1 + 3.3
    b.plot([xa, xa, xb, xb], [yb + 0.08, yb, yb, yb + 0.08], color=INK, lw=1)
    b.text((xa + xb) / 2, yb - 0.06, "Hox genes give each segment an identity", ha="center", va="top", fontsize=9)
    b.set_xlim(-0.2, 11)
    b.set_ylim(-1.2, 3.2)
    b.set_title("(b) Side view: brain vesicles, and the hindbrain's segments with the motor\n"
                "neurons for feeding (approximate positions)", fontsize=10)
    fig.suptitle("Patterning the neural tube (schematic)", fontsize=11)
    save(fig, "neural-tube-patterning.svg")


GLIA = "#5b6b7b"       # radial glia
WALL = "#e6dcf1"       # brain wall (pale version of PURPLE, the neural tube)
FLUID = "#d5e8f5"      # fluid in the hollow of the tube / ventricles


def _climber(ax, x, y, lead, trail=0.3, fc=PURPLE, s=1.0, z=6):
    """A migrating neuron on a vertical fibre: cell body at (x, y), leading process up, trailing one down."""
    ax.plot([x, x], [y, y + lead], color=fc, lw=2.6 * s, solid_capstyle="round", zorder=z)
    ax.plot([x, x], [y, y - trail], color=fc, lw=1.3 * s, solid_capstyle="round", zorder=z)
    for d in (-0.07, 0.0, 0.07):
        ax.plot([x, x + d * s], [y + lead, y + lead + 0.1 * s], color=fc, lw=1.2 * s, zorder=z)
    ax.add_patch(Ellipse((x, y), 0.17 * s, 0.34 * s, fc=fc, ec=INK, lw=0.6, zorder=z + 1))


def neuronal_migration():
    fig = plt.figure(figsize=(14, 11.8))
    top, bottom = fig.subfigures(2, 1, height_ratios=[0.66, 1.0], hspace=0.0)
    top.suptitle("Where neurogenesis happens: in the wall of the hollow tube, at its front end", fontsize=12, x=0.01, y=0.985,
                 ha="left", va="top", weight="bold")
    top.subplots_adjust(top=0.8, bottom=0.03, left=0.01, right=0.99, wspace=0.05)
    axs = top.subplots(1, 3, gridspec_kw=dict(width_ratios=[0.95, 0.75, 1.6]))
    for ax in axs:
        blank_axes(ax)

    # ---- side view of the head, with the cutting plane ----
    ax = axs[0]
    ax.set_title("Side view of the fetal head:\ncut the forebrain crosswise here", fontsize=10.5)
    ax.add_patch(Circle((0, 0.15), 1.12, fc="#f9e6e2", ec=BLUE, lw=2, zorder=1))
    ax.add_patch(Rectangle((-0.15, -1.45), 0.8, 0.75, fc="#f9e6e2", ec="none", zorder=1.5))
    ax.plot([-0.15, -0.15], [-1.45, -0.94], color=BLUE, lw=2, zorder=2)
    ax.plot([0.65, 0.65], [-1.45, -0.74], color=BLUE, lw=2, zorder=2)
    ax.add_patch(Ellipse((-1.12, -0.12), 0.24, 0.26, fc="#f9e6e2", ec=BLUE, lw=2, zorder=0.5))  # nose
    ax.plot([0.42, 0.42], [-1.45, -0.3], color=PURPLE, lw=7, zorder=2, solid_capstyle="butt")  # cord, brainstem
    ax.add_patch(Ellipse((0.66, -0.3), 0.42, 0.34, fc="#b7a2d0", ec=INK, lw=0.7, zorder=3))
    ax.add_patch(Ellipse((0.02, 0.35), 1.7, 1.2, fc=PURPLE, ec=INK, lw=0.8, alpha=0.9, zorder=3))
    ax.text(0.27, 0.35, "forebrain", color="white", fontsize=9.5, ha="center", va="center", zorder=5)
    ax.plot([-0.25, -0.25], [-0.55, 1.5], color=INK, lw=1.8, ls="--", zorder=6)
    ax.text(-1.32, -0.12, "face", fontsize=9, ha="right", va="center")
    _label(ax, "spinal cord", (0.45, -1.25), (0.85, -1.25), fs=9)
    ax.set_xlim(-1.75, 1.6)
    ax.set_ylim(-1.5, 1.55)

    # ---- the early tube ----
    ax = axs[1]
    ax.set_title("The cut face, early:\na thin-walled tube", fontsize=10.5)
    ax.add_patch(Ellipse((0, 0.1), 1.3, 1.6, fc=WALL, ec=INK, lw=1, zorder=2))
    ax.add_patch(Ellipse((0, 0.1), 0.86, 1.16, fc=FLUID, ec=RED, lw=2, zorder=3))
    ax.text(0, 0.1, "fluid", fontsize=9, ha="center", va="center", zorder=5)
    ax.text(0, -1.15, "stem cells line\nthe hollow (red line)", fontsize=9, ha="center", va="center", color=RED)
    ax.annotate("", xy=(1.3, 0.1), xytext=(0.85, 0.1), arrowprops=dict(arrowstyle="-|>", color=INK, lw=2))
    ax.set_xlim(-1.0, 1.4)
    ax.set_ylim(-1.5, 1.55)

    # ---- coronal section of the forebrain ----
    ax = axs[2]
    ax.set_title("The same cut, around week 13 after fertilization: the tube has ballooned into two hemispheres.\n"
                 "The hollow is still there (the ventricles), and the wall has thickened", fontsize=10.5)
    ax.add_patch(Ellipse((0, -0.55), 1.0, 1.25, fc=WALL, ec=INK, lw=1, zorder=1))
    t = np.linspace(0, 2 * np.pi, 300)
    for s in (-1, 1):
        cx, cy = s * 0.98, 0.15
        ax.add_patch(Ellipse((cx, cy), 1.9, 2.3, fc=WALL, ec=INK, lw=1, zorder=2))
        vx, vy = cx + s * 0.0 + 0.5 * np.cos(t), cy + 0.12 + 0.66 * np.sin(t)
        ax.fill(vx, vy, fc=FLUID, ec=RED, lw=2, zorder=3)
        for a in np.radians(np.arange(-10, 191, 13)):
            aa = a if s > 0 else np.pi - a
            ax.plot([cx + 0.52 * np.cos(aa), cx + 0.94 * np.cos(aa)],
                    [cy + 0.12 + 0.68 * np.sin(aa), cy + 1.13 * np.sin(aa)], color=GLIA, lw=0.9, zorder=2.5)
        # ganglionic eminence: a bulge from the floor into the ventricle
        ax.add_patch(Ellipse((cx + s * 0.2, cy - 0.47), 0.72, 0.56, fc="#f3c6a5", ec=ORANGE, lw=1.2, zorder=4))
        ax.annotate("", xy=(cx + s * 0.62, cy + 0.72), xytext=(cx + s * 0.5, cy - 0.45), zorder=7,
                    arrowprops=dict(arrowstyle="-|>", color=ORANGE, lw=2.4,
                                    connectionstyle=f"arc3,rad={0.32 * s}"))
    ax.plot([0, 0], [-0.95, -0.35], color=RED, lw=2.5, zorder=3)
    zx0, zx1, zy0, zy1 = 0.8, 1.16, 0.84, 1.36
    ax.add_patch(Rectangle((zx0, zy0), zx1 - zx0, zy1 - zy0, fc="none", ec=INK, lw=2, zorder=8))
    ax.text(-0.98, 0.4, "ventricle\n(fluid)", fontsize=9, ha="center", va="center", zorder=8)
    _label(ax, "close-up below", (zx1, 1.25), (1.75, 1.35), fs=9.5)
    _label(ax, "radial glia fibers\nspan the wall", (1.79, 0.62), (2.15, 0.85), fs=9)
    _label(ax, "interneurons migrate\nsideways into the cortex", (1.79, -0.1), (2.15, 0.1), fs=9)
    _label(ax, "ganglionic eminence:\nwhere interneurons are born", (1.4, -0.4), (2.15, -0.65), fs=9)
    _label(ax, "outer surface of\nthe brain (pia)", (-1.75, 0.8), (-2.15, 1.1), fs=9, ha="right")
    _label(ax, "wall: the future\ncortex", (-1.72, 0.25), (-2.15, 0.25), fs=9, ha="right")
    _label(ax, "stem cells line the\nventricle (red line)", (-1.46, 0.05), (-2.15, -0.5), fs=9, ha="right")
    ax.set_xlim(-3.25, 3.6)
    ax.set_ylim(-1.3, 1.55)

    # ---- bottom row -----------------------------------------------------------------------------------------
    bottom.suptitle("The climb: from the ventricle, up the fibers, towards the outer surface", fontsize=12, x=0.01,
                    y=0.985, ha="left", va="top", weight="bold")
    bottom.subplots_adjust(top=0.9, bottom=0.02, left=0.01, right=0.99, wspace=0.04)
    axs = bottom.subplots(1, 2, gridspec_kw=dict(width_ratios=[1.55, 1.0]))
    for ax in axs:
        blank_axes(ax)
    ax = axs[0]
    ax.set_title("Close-up of the wall (the box above)", fontsize=10.5)
    W = 4.6
    zones = [(-0.55, 0.0, FLUID, "ventricle (fluid)"),
             (0.0, 0.8, "#f2c9c6", "ventricular zone:\nstem cells divide here"),
             (0.8, 1.35, "#f7dedb", "subventricular zone:\nmore divisions"),
             (1.35, 3.35, "#f4f1f8", "intermediate zone:\nthe climb (later,\nwhite matter)"),
             (3.35, 4.75, WALL, "cortical plate:\nthe future gray matter,\nwhere neurons stop"),
             (4.75, 5.15, "#efeaf5", "marginal zone")]
    for y0, y1, c, name in zones:
        ax.add_patch(Rectangle((0, y0), W, y1 - y0, fc=c, ec="none", zorder=0))
        ax.text(-0.12, (y0 + y1) / 2, name, fontsize=9, ha="right", va="center")
    ax.plot([0, W], [5.15, 5.15], color=INK, lw=2.5)
    ax.plot([0, W], [0, 0], color=RED, lw=2.5)
    ax.text(W / 2, 5.27, "outer surface of the brain (pia)", fontsize=9, ha="center", va="bottom")
    fibres = [0.55, 1.45, 2.35, 3.25, 4.15]
    rng = np.random.default_rng(5)
    for x in np.arange(0.16, W, 0.225):       # settled neurons, in rows
        for y in (3.58, 3.86, 4.14):
            xx = x + (0.11 if y == 3.86 else 0)
            if xx < W - 0.1 and min(abs(xx - f) for f in fibres) > 0.1:
                ax.add_patch(Ellipse((xx, y + rng.uniform(-0.02, 0.02)), 0.14, 0.2, fc="#b7a2d0", ec=INK, lw=0.4,
                                     zorder=3))
    for x in fibres:
        ax.plot([x, x], [0, 5.13], color=GLIA, lw=2, zorder=2)
        ax.plot([x - 0.12, x, x + 0.12], [5.12, 4.98, 5.12], color=GLIA, lw=2, zorder=2)
        ax.plot([x - 0.08, x + 0.08], [0.03, 0.03], color=GLIA, lw=4, zorder=2)
        ax.add_patch(Ellipse((x, 0.36), 0.26, 0.42, fc=GLIA, ec=INK, lw=0.6, zorder=4))
    off = 0.11
    _cell(ax, fibres[0] + 0.24, 0.62, 0.12, PURPLE, z=6)                      # 1 born
    _climber(ax, fibres[1] + off, 1.75, 0.5)                                  # 2 climbing
    _climber(ax, fibres[2] + off, 2.65, 0.5)
    _climber(ax, fibres[3] + off, 3.8, 0.5)                                   # 3 passing older neurons
    x4 = fibres[4] + off                                                      # 4 translocation
    ax.plot([x4, x4], [4.45, 5.0], color=PURPLE, lw=2.6, zorder=6)
    for d in (-0.13, 0.0, 0.13):
        ax.plot([x4, x4 + d], [5.0, 5.12], color=PURPLE, lw=1.6, zorder=6)
    ax.plot([x4, x4], [4.45, 4.1], color=PURPLE, lw=1.3, zorder=6)
    ax.add_patch(Ellipse((x4, 4.45), 0.17, 0.34, fc=PURPLE, ec=INK, lw=0.6, zorder=7))
    for x, y in ((fibres[1] + 0.33, 1.6), (fibres[2] + 0.33, 2.5)):
        ax.annotate("", xy=(x, y + 0.65), xytext=(x, y), arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.6),
                    zorder=6)
    ax.plot([0.28, 0.62], [1.62, 1.62], color=ORANGE, lw=2.6, zorder=6)       # interneuron, moving sideways
    ax.add_patch(Ellipse((0.28, 1.62), 0.34, 0.17, fc=ORANGE, ec=INK, lw=0.6, zorder=7))
    ax.annotate("", xy=(1.0, 1.62), xytext=(0.66, 1.62), arrowprops=dict(arrowstyle="-|>", color=ORANGE, lw=1.6),
                zorder=6)
    num = dict(fontsize=9, ha="center", va="center", zorder=12,
               bbox=dict(boxstyle="circle,pad=0.18", fc="white", ec=INK, lw=0.8))
    ax.text(fibres[0] + 0.52, 0.62, "1", **num)
    ax.text(fibres[1] - 0.24, 1.85, "2", **num)
    ax.text(fibres[3] - 0.24, 4.42, "3", **num)
    ax.text(fibres[4] - 0.24, 4.5, "4", **num)
    ax.text(0.28, 1.98, "5", **num)
    notes = [(0.55, "1", "A neuron is born when a radial\nglial cell divides"),
             (1.62, "5", "An interneuron arrives sideways,\nfrom the ganglionic eminence"),
             (2.45, "2", "It climbs the fiber: leading\nprocess first, then the nucleus"),
             (3.75, "3", "It squeezes past the neurons\nthat arrived before it"),
             (4.62, "4", "Near the top, it anchors its tip and\npulls itself up (somal translocation)")]
    for y, n, txt in notes:
        ax.text(W + 0.25, y, n, **num)
        ax.text(W + 0.45, y, txt, fontsize=9, va="center")
    ax.text(W + 0.25, -0.3, "Grey: radial glia. Each is one cell:\nbody at the bottom, one long\nfiber up to the surface",
            fontsize=9, va="center", color=GLIA)
    ax.set_xlim(-1.75, 7.2)
    ax.set_ylim(-0.6, 5.5)

    # ---- inside-out ----
    ax = axs[1]
    ax.set_title("The result: the cortex is built inside-out", fontsize=10.5)
    shades = ["#3f2a63", "#7b5ea7", "#c3b0dc"]
    names = ["first-born", "later", "last-born"]
    for k in range(3):
        x0 = k * 1.45
        ax.add_patch(Rectangle((x0, 0), 1.1, 0.5, fc="#f2c9c6", ec="none", zorder=0))
        ax.add_patch(Rectangle((x0, 0.5), 1.1, 1.5, fc="#f4f1f8", ec="none", zorder=0))
        h = 0.75 * (k + 1)
        ax.add_patch(Rectangle((x0, 2.0), 1.1, h + 0.3, fc=WALL, ec="none", zorder=0))
        ax.plot([x0, x0 + 1.1], [0, 0], color=RED, lw=2.5)
        ax.plot([x0, x0 + 1.1], [2.3 + h, 2.3 + h], color=INK, lw=2.5)
        ax.plot([x0 + 0.55] * 2, [0, 2.3 + h], color=GLIA, lw=2, zorder=1)
        ax.add_patch(Ellipse((x0 + 0.55, 0.25), 0.2, 0.32, fc=GLIA, ec=INK, lw=0.6, zorder=4))
        for j in range(k + 1):
            for r in range(2):
                for px in (0.14, 0.36, 0.76, 0.98):
                    ax.add_patch(Ellipse((x0 + px, 2.2 + 0.75 * j + 0.34 * r), 0.16, 0.24, fc=shades[j], ec=INK,
                                         lw=0.5, zorder=3))
        _climber(ax, x0 + 0.64, 1.1, 0.35, trail=0.25, fc=shades[k], s=0.95)
        ax.annotate("", xy=(x0 + 0.85, 1.75), xytext=(x0 + 0.85, 0.85),
                    arrowprops=dict(arrowstyle="-|>", color=shades[k], lw=1.8))
        ax.text(x0 + 0.55, -0.2, ["early", "middle", "late"][k], fontsize=10, ha="center", va="top")
    for j in range(3):
        ax.text(4.12, 2.37 + 0.75 * j, f"{names[j]}:\n" + ["deep layers", "middle layers", "upper layers"][j],
                fontsize=9, va="center", color=INK)
    ax.text(2.0, -0.62, "Each new wave climbs past the earlier ones and stops just under\n"
            "the surface, so the newest neurons always end up outermost.", fontsize=9, ha="center", va="top")
    ax.set_xlim(-0.2, 5.3)
    ax.set_ylim(-1.2, 5.0)
    save(fig, "neuronal-migration.svg")


def neuron_motility():
    actin, mtub, centro = RED, "#1f7a6d", YELLOW
    fig, ax = plt.subplots(figsize=(14, 8.6))
    blank_axes(ax)
    n0, n1 = 2.1, 3.1                         # height of the nucleus before and after one cycle
    tip0, tip1, tail0, tail1 = 3.9, 5.0, 0.7, 1.7
    dx = 4.7
    # (nucleus, centrosome, tip, tail)
    steps = [(n0, 2.75, tip1, tail0), (n1, 3.95, tip1, tail0), (n1, 3.75, tip1, tail1)]
    titles = ["1. Reach", "2. Move the nucleus (nucleokinesis)", "3. Let go behind"]
    texts = ["The leading process extends. The growth\ncone at its tip explores and picks a direction.\n"
             "The nucleus stays where it is.",
             "The centrosome moves up first. Microtubules\npull the nucleus up after it, while actin and\n"
             "myosin squeeze from behind.",
             "The trailing process retracts. The whole\ncell has now moved up one step, and\nthe cycle repeats."]

    def outline(cx, nuc, tip, tail, swell=None):
        y = np.linspace(tail, tip, 300)
        w = 0.09 + 0.33 * np.exp(-((y - nuc) / 0.42) ** 2)
        w += 0.06 * np.clip((y - nuc) / (tip - nuc), 0, 1)
        if swell is not None:
            w += 0.1 * np.exp(-((y - swell) / 0.25) ** 2)
        w *= np.clip((y - tail) / 0.35, 0.12, 1)
        w += 0.24 * np.exp(-((y - tip) / 0.17) ** 2)          # growth cone
        return np.r_[cx - w, (cx + w)[::-1]], np.r_[y, y[::-1]]

    for y, t in ((n0, "nucleus\nstarts here"), (n1, "nucleus\nends here")):
        ax.plot([-0.75, 2 * dx + 0.9], [y, y], color=GREY, lw=1, ls=(0, (4, 4)), zorder=0)
        ax.text(-0.85, y, t, fontsize=9, ha="right", va="center", color=GREY)

    for k, ((nuc, cen, tip, tail), title, text) in enumerate(zip(steps, titles, texts)):
        cx = k * dx
        ax.text(cx + 0.45, 6.35, title, fontsize=12, weight="bold", ha="center")
        ax.text(cx + 0.45, -0.1, text, fontsize=10, ha="center", va="top")
        ax.add_patch(Rectangle((cx - 0.62, 0.2), 0.16, 5.8, fc=GLIA, ec=INK, lw=0.6, zorder=1))   # glial fibre
        ox, oy = outline(cx, nuc, tip, tail, swell=cen if k == 1 else None)
        ax.fill(ox, oy, fc="#cdbbe4", ec=PURPLE, lw=1.8, zorder=3)
        # growth cone: actin-filled fingers
        for a in np.radians([35, 62, 90, 118, 145]):
            ax.plot([cx + 0.16 * np.cos(a), cx + 0.5 * np.cos(a)],
                    [tip - 0.03 + 0.05 * np.sin(a), tip - 0.03 + 0.42 * np.sin(a)],
                    color=actin, lw=2.4, solid_capstyle="round", zorder=4)
        # microtubules: along the leading process, and a cage round the nucleus
        for d in (-0.05, 0.05):
            ax.plot([cx + d, cx + d], [cen, tip - 0.2], color=mtub, lw=1.6, zorder=4)
        for r in (0.29, 0.2):
            for s in (-1, 1):
                t = np.linspace(0, 1, 60)
                yy = cen + (nuc - 0.2 - cen) * t
                ax.plot(cx + s * r * np.sin(np.pi / 2 * np.clip(1.25 * t, 0, 1)), yy, color=mtub, lw=1.6,
                        zorder=6 if r < 0.25 else 4)
        ax.add_patch(Ellipse((cx, nuc), 0.5, 0.72, fc="#5a3f86", ec=INK, lw=0.8, zorder=5))
        ax.add_patch(Circle((cx, cen), 0.085, fc=centro, ec=INK, lw=0.9, zorder=8))

    big = dict(arrowstyle="-|>,head_width=0.35,head_length=0.7", color=INK, lw=2.6)
    # step 1: old tip as a ghost
    ax.plot([-0.16, -0.16, 0.16, 0.16], [tip0 - 0.25, tip0, tip0, tip0 - 0.25], color=INK, lw=1.2, ls=":", zorder=7)
    ax.annotate("", xy=(0.75, tip1), xytext=(0.75, tip0), arrowprops=big, zorder=9)
    _label(ax, "growth cone", (0.3, tip1 + 0.2), (0.85, 5.55), fs=9.5)
    _label(ax, "tip was here", (0.17, tip0 - 0.1), (1.0, tip0 - 0.2), fs=9.5)
    _label(ax, "leading process", (0.13, 3.3), (1.0, 3.38), fs=9.5)
    _label(ax, "centrosome", (0.08, 2.75), (1.0, 2.75), fs=9.5)
    _label(ax, "nucleus", (0.25, n0 - 0.12), (1.0, 1.8), fs=9.5)
    _label(ax, "trailing process", (0.08, 1.0), (1.0, 1.0), fs=9.5)
    ax.text(-0.72, 0.75, "radial glia\nfiber", fontsize=9.5, ha="right", va="center", color=GLIA)
    # step 2
    c = dx
    ax.add_patch(Ellipse((c, n0), 0.5, 0.72, fc="none", ec=INK, lw=1.2, ls=":", zorder=7))
    ax.annotate("", xy=(c + 0.75, n1 + 0.1), xytext=(c + 0.75, n0 - 0.1), arrowprops=big, zorder=9)
    _label(ax, "centrosome\nleads", (c + 0.08, 3.95), (c + 1.0, 4.3), fs=9.5)
    _label(ax, "microtubule cage\npulls the nucleus", (c + 0.27, 3.3), (c + 1.0, 3.55), fs=9.5)
    _label(ax, "nucleus was\nhere", (c + 0.25, n0 - 0.1), (c + 1.0, 1.75), fs=9.5)
    for yy, w in ((2.6, 0.24), (2.48, 0.19)):
        ax.add_patch(matplotlib.patches.Arc((c, yy + 0.1), 2 * w, 0.3, theta1=180, theta2=360, color=actin, lw=3,
                                            zorder=7))
    for s in (-1, 1):
        ax.annotate("", xy=(c + s * 0.18, 2.5), xytext=(c + s * 0.43, 2.32),
                    arrowprops=dict(arrowstyle="-|>", color=actin, lw=1.6), zorder=9)
    _label(ax, "actin and myosin\nsqueeze from behind", (c + 0.2, 2.6), (c + 1.0, 2.6), fs=9.5)
    # step 3
    c = 2 * dx
    gy = np.linspace(tail0, tail1 + 0.25, 40)
    for s in (-1, 1):
        ax.plot(c + s * 0.09 * np.clip((gy - tail0) / 0.35, 0.12, 1), gy, color=INK, lw=1.2, ls=":", zorder=2)
    ax.annotate("", xy=(c + 0.45, tail1 + 0.15), xytext=(c + 0.45, tail0), arrowprops=big, zorder=9)
    _label(ax, "trailing process\nwas here", (c + 0.1, 1.05), (c + 0.8, 1.05), fs=9.5)
    _label(ax, "nucleus has moved\none step up", (c + 0.25, n1), (c + 0.8, 3.45), fs=9.5)
    ax.text(-0.72, 5.75, "outer surface of\nthe brain is this way ↑", fontsize=9.5, ha="right", va="center", color=GREY)
    ax.text(-0.72, 0.2, "ventricle is\nthis way ↓", fontsize=9.5, ha="right", va="center", color=GREY)
    handles = [plt.Line2D([], [], color=actin, lw=3, label="actin (with myosin, behind the nucleus)"),
               plt.Line2D([], [], color=mtub, lw=3, label="microtubules (with dynein, Lis1 and Ndel1)"),
               plt.Line2D([], [], color=centro, marker="o", mec=INK, lw=0, ms=9, label="centrosome"),
               plt.Line2D([], [], color=INK, ls=":", lw=1.4, label="where it was before this step")]
    ax.legend(handles=handles, loc="upper center", bbox_to_anchor=(0.5, 0.03), ncol=4, frameon=False, fontsize=10)
    ax.set_xlim(-2.9, 2 * dx + 2.7)
    ax.set_ylim(-1.35, 6.7)
    save(fig, "neuron-motility.svg")


# ---------------------------------------------------------------------------------------------
# Part 3
# ---------------------------------------------------------------------------------------------

SYN = ORANGE           # synapses
TARGET = "#9aa3ad"     # neurons that receive the connections


def _curve(ax, p0, p1, bend=0.0, ghost=False, color=PURPLE, lw=1.8, z=4):
    """A gently bent process from p0 to p1. Ghosts (retracted processes) are dotted grey."""
    t = np.linspace(0, 1, 60)
    p0, p1 = np.asarray(p0, float), np.asarray(p1, float)
    d = p1 - p0
    nrm = np.array([-d[1], d[0]]) / (np.hypot(*d) + 1e-9)
    pts = p0[None] + t[:, None] * d[None] + bend * np.sin(np.pi * t)[:, None] * nrm[None]
    if ghost:
        ax.plot(pts[:, 0], pts[:, 1], color=GREY, lw=1.1, ls=(0, (1.5, 2)), zorder=z - 1)
    else:
        ax.plot(pts[:, 0], pts[:, 1], color=color, lw=lw, solid_capstyle="round", zorder=z)


def _syn(ax, x, y, r=0.085):
    ax.add_patch(Circle((x, y), r, fc=SYN, ec=INK, lw=0.6, zorder=8))


def _pyramid(ax, x, y, fc, s=0.22):
    ax.add_patch(plt.Polygon([(x - s, y - s * 0.8), (x + s, y - s * 0.8), (x, y + s * 1.1)],
                             fc=fc, ec=INK, lw=0.6, zorder=7))


def synapse_pruning():
    fig, ax = plt.subplots(figsize=(15, 12.4))
    blank_axes(ax)
    ax.set_xlim(-0.4, 16.4)
    ax.set_ylim(-1.3, 12.6)
    arrow = dict(arrowstyle="-|>", color=INK, lw=1.6, mutation_scale=16)

    def title(x, y, t):
        ax.text(x, y, t, fontsize=12.5, weight="bold", ha="left", va="bottom")

    def state(x, y, t):
        ax.text(x, y, t, fontsize=10.5, ha="center", va="top", color="#555555", style="italic")

    # ---- The parts ----------------------------------------------------------------------
    title(-0.3, 12.0, "The parts")
    sx, sy = 0.9, 9.5
    for a, L in ((130, 0.75), (165, 0.8), (200, 0.75), (235, 0.6), (100, 0.55)):
        a = np.radians(a)
        ex, ey = sx + L * np.cos(a), sy + L * np.sin(a)
        ax.plot([sx, ex], [sy, ey], color=PURPLE, lw=1.6, zorder=4)
        for f in (-25, 25):
            b = a + np.radians(f)
            ax.plot([ex, ex + 0.22 * np.cos(b)], [ey, ey + 0.22 * np.sin(b)], color=PURPLE, lw=1.1, zorder=4)
    _cell(ax, sx, sy, 0.3, PURPLE, z=6)
    bp = (3.0, sy)
    ax.plot([sx + 0.3, bp[0]], [sy, sy], color=PURPLE, lw=2.4, zorder=4)
    tx, ty = 4.75, 9.5
    tips = [(3.95, 10.3), (4.05, 9.5), (3.95, 8.7)]
    for (ex, ey), bend in zip(tips, (0.12, 0.0, -0.12)):
        _curve(ax, bp, (ex, ey), bend)
        ax.plot([ex + 0.06, tx], [ey, ty], color=TARGET, lw=1.6, zorder=3)
        _syn(ax, ex, ey)
    _cell(ax, tx, ty, 0.24, TARGET, z=6)
    _label(ax, "cell body", (sx, sy - 0.3), (0.2, 7.85), fs=9.5)
    _label(ax, "dendrites: receive\nconnections", (sx - 0.55, sy + 0.55), (-0.3, 11.35), fs=9.5)
    _label(ax, "axon: sends\nsignals out", (2.0, sy), (1.6, 11.35), fs=9.5)
    _label(ax, "axon branches", (3.5, 9.9), (3.0, 11.35), fs=9.5)
    _label(ax, "synapse: where a branch\ntouches another neuron and\nthe signal crosses to it", (3.95, 8.7),
           (2.0, 7.6), fs=9.5)
    _label(ax, "another neuron", (tx + 0.2, ty - 0.12), (4.3, 8.25), fs=9.5)

    # ---- A. branches --------------------------------------------------------------------
    title(6.0, 12.0, "A. An axon sprouts many branches; the ones that make synapses stay")

    def branches(x0, after):
        ax.add_patch(FancyBboxPatch((x0 + 1.85, 7.6), 2.75, 3.6, boxstyle="round,pad=0,rounding_size=0.15",
                                    fc="#eef0f2", ec="none", zorder=0))
        ax.text(x0 + 3.22, 11.05, "target area", fontsize=9, ha="center", va="top", color=GREY)
        bp = (x0 + 1.45, 9.35)
        ax.plot([x0, bp[0]], [9.35, 9.35], color=PURPLE, lw=2.4, zorder=4)
        n1, n2 = (x0 + 4.1, 10.25), (x0 + 4.1, 8.3)
        ends = [((x0 + 3.45, 10.45), True, n1, 0.15), ((x0 + 2.55, 10.75), False, None, 0.2),
                ((x0 + 2.4, 9.75), False, None, 0.05), ((x0 + 3.35, 9.05), True, n2, -0.05),
                ((x0 + 3.45, 8.0), True, n2, -0.15), ((x0 + 2.55, 7.95), False, None, -0.15),
                ((x0 + 3.0, 9.65), False, None, 0.0)]
        for n in (n1, n2):
            _cell(ax, *n, 0.24, TARGET, z=6)
        for (e, syn, n, bend) in ends:
            if n is not None:
                ax.plot([e[0] + 0.05, n[0]], [e[1], n[1]], color=TARGET, lw=1.6, zorder=3)
            _curve(ax, bp, e, bend, ghost=after and not syn)
            if syn:
                _syn(ax, *e)

    branches(6.2, False)
    branches(11.3, True)
    ax.annotate("", xy=(11.15, 9.35), xytext=(10.45, 9.35), arrowprops=arrow)
    state(8.6, 7.45, "before: many branches,\nonly some make synapses")
    state(13.7, 7.45, "after: branches without synapses\nhave retracted (dotted)")

    # ---- B. muscle ----------------------------------------------------------------------
    title(-0.3, 6.25, "B. Each muscle fiber ends up with one motor neuron")
    colA, colB = PURPLE, TEAL

    def muscle(x0, after):
        fibers = (x0 + 1.0, x0 + 2.3)
        for k, fx in enumerate(fibers):
            ax.add_patch(FancyBboxPatch((fx - 0.22, 0.2), 0.44, 2.9, boxstyle="round,pad=0,rounding_size=0.2",
                                        fc="#f3cfcb", ec=RED, lw=1.2, zorder=2))
        somas = ((x0 + 0.35, 5.0, colA), (x0 + 2.95, 5.0, colB))
        for i, (nx, ny, c) in enumerate(somas):
            _cell(ax, nx, ny, 0.27, c, z=6)
            bp = (nx, 4.05)
            ax.plot([nx, nx], [ny - 0.27, bp[1]], color=c, lw=2.4, zorder=4)
            for j, fx in enumerate(fibers):
                end = (fx + (-0.09 if i == 0 else 0.09), 2.75)
                keep = (i == j) or not after
                _curve(ax, bp, end, 0.12 if i == 0 else -0.12, ghost=not keep, color=c, lw=2.0)
                if keep:
                    _syn(ax, *end, r=0.08)

    muscle(0.0, False)
    muscle(4.3, True)
    ax.annotate("", xy=(4.35, 3.4), xytext=(3.55, 3.4), arrowprops=arrow)
    for nx, k in ((0.35, 1), (2.95, 2)):
        ax.text(nx, 5.35, f"motor\nneuron {k}", fontsize=9.5, ha="center", va="bottom")
    _label(ax, "muscle fiber", (1.0, 1.0), (-0.35, 0.3), fs=9.5, ha="right")
    _label(ax, "synapses", (2.39, 2.75), (3.15, 2.2), fs=9.5)
    state(1.65, -0.05, "before: each fiber\nhas synapses from both")
    state(5.95, -0.05, "after: each fiber has one;\neach neuron still has a fiber")

    # ---- C. whole branches --------------------------------------------------------------
    title(8.3, 6.25, "C. Deep-layer cortical neurons prune whole branches")
    vis, mot = BLUE, PURPLE

    def pathways(x0, after):
        ax.add_patch(FancyBboxPatch((x0, 4.8), 3.1, 0.75, boxstyle="round,pad=0,rounding_size=0.12",
                                    fc=WALL, ec="none", zorder=1))
        ax.text(x0 + 0.75, 5.62, "visual cortex", fontsize=9, ha="center", va="bottom")
        ax.text(x0 + 2.35, 5.62, "motor cortex", fontsize=9, ha="center", va="bottom")
        ax.add_patch(FancyBboxPatch((x0 + 0.0, 2.35), 1.0, 0.65, boxstyle="round,pad=0,rounding_size=0.1",
                                    fc="#e9e9e9", ec=GREY, lw=0.8, zorder=1))
        ax.text(x0 + 0.5, 2.67, "midbrain\n(visual)", fontsize=8.5, ha="center", va="center")
        ax.add_patch(FancyBboxPatch((x0 + 1.75, 0.25), 1.25, 0.65, boxstyle="round,pad=0,rounding_size=0.1",
                                    fc="#e9e9e9", ec=GREY, lw=0.8, zorder=1))
        ax.text(x0 + 2.37, 0.57, "spinal cord", fontsize=8.5, ha="center", va="center")
        for nx, c, keep_mid in ((x0 + 0.75, vis, True), (x0 + 2.35, mot, False)):
            _pyramid(ax, nx, 5.15, c)
            bp = (nx, 4.0)
            ax.plot([nx, nx], [4.97, bp[1]], color=c, lw=2.4, zorder=4)
            mid_end = (x0 + (0.35 if c == vis else 0.7), 3.0)
            sp_end = (x0 + (2.1 if c == vis else 2.6), 0.9)
            _curve(ax, bp, mid_end, 0.1, ghost=after and not keep_mid, color=c, lw=2.0)
            _curve(ax, bp, sp_end, -0.1, ghost=after and keep_mid, color=c, lw=2.0)

    pathways(8.6, False)
    pathways(12.9, True)
    ax.annotate("", xy=(12.75, 3.4), xytext=(11.95, 3.4), arrowprops=arrow)
    state(10.15, -0.05, "before: neurons in both areas\nsend branches to both targets")
    state(14.45, -0.05, "after: each keeps the branch\nthat suits its area")

    # legend
    ax.plot([0.0, 0.5], [-1.15, -1.15], color=GREY, lw=1.1, ls=(0, (1.5, 2)))
    ax.text(0.6, -1.15, "retracted (where a branch was before)", fontsize=9.5, va="center")
    _syn(ax, 5.0, -1.15)
    ax.text(5.2, -1.15, "synapse", fontsize=9.5, va="center")
    save(fig, "synapse-pruning.svg")


def landscape_pitchfork():
    x = np.linspace(-1.9, 1.9, 400)
    fig, axes = plt.subplots(1, 4, figsize=(14, 3.4), width_ratios=[1, 1, 1, 1.3])
    labels = [(-1.0, "light push: one valley\n(ruler stays straight)"),
              (0.0, "near the critical push:\nthe valley flattens"),
              (1.0, "hard push: two valleys\n(bent left or bent right)")]
    for ax, (r, lab) in zip(axes[:3], labels):
        V = x ** 4 / 4 - r * x ** 2 / 2
        ax.plot(x, V, color=INK, lw=2)
        mins = [0.0] if r <= 0 else [-np.sqrt(r), np.sqrt(r)]
        for m in mins:
            ax.plot(m, m ** 4 / 4 - r * m ** 2 / 2 + 0.12, "o", ms=11, color=RED)
        ax.set_title(lab, fontsize=9.5)
        ax.set_xticks([])
        ax.set_yticks([])
        ax.set_ylim(-0.6, 2.3)
        ax.set_xlabel("state (how far the ruler bends)")
    axes[0].set_ylabel("potential (the landscape)")
    ax = axes[3]
    r = np.linspace(-1.5, 1.5, 300)
    ax.plot(r[r <= 0], 0 * r[r <= 0], color=INK, lw=2.2, label="stable (an attractor)")
    ax.plot(r[r >= 0], 0 * r[r >= 0], color=INK, lw=1.6, ls="--", label="unstable")
    rp = r[r >= 0]
    ax.plot(rp, np.sqrt(rp), color=INK, lw=2.2)
    ax.plot(rp, -np.sqrt(rp), color=INK, lw=2.2)
    ax.set_xlabel("control parameter (how hard you push)")
    ax.set_ylabel("resting states")
    ax.axvline(0, color=GREY, lw=0.8, ls=":")
    ax.text(0.05, -1.15, "bifurcation", color=GREY, fontsize=9)
    ax.legend(frameon=False, fontsize=8.5, loc="upper left")
    ax.set_title("Bifurcation diagram", fontsize=9.5)
    fig.suptitle("A pitchfork bifurcation, as in a ruler pushed from both ends (schematic; "
                 r"$V(x) = x^4/4 - r\,x^2/2$)", fontsize=11)
    fig.subplots_adjust(top=0.78, wspace=0.3)
    save(fig, "pitchfork.svg")


def hkb():
    phi = np.linspace(-np.pi / 2, 3 * np.pi / 2, 500)
    fig, (a, b) = plt.subplots(1, 2, figsize=(13, 4.4), width_ratios=[1, 1.25])
    ratios = [1.0, 0.5, 0.25, 0.1]
    for i, ba in enumerate(ratios):
        V = -np.cos(phi) - ba * np.cos(2 * phi)
        off = -i * 1.6
        V = V - V.min() + off
        a.plot(phi, V, color=INK, lw=1.8)
        a.text(-np.pi / 2 - 0.1, V[0], f"b/a = {ba}", ha="right", va="center", fontsize=9)
        for p in (0, np.pi):
            stable = p == 0 or ba > 0.25
            vv = np.interp(p, phi, V)
            if stable:
                a.plot(p, vv + 0.18, "o", ms=9, color=RED if p else BLUE)
    a.set_xticks([0, np.pi])
    a.set_xticklabels(["0\nin-phase", "π\nanti-phase"])
    a.set_yticks([])
    a.spines["left"].set_visible(False)
    a.set_xlim(-np.pi / 2 - 1.3, 3 * np.pi / 2)
    a.set_title("(a) The HKB landscape as movement frequency rises\n(b/a falls): the anti-phase valley disappears",
                fontsize=10)
    a.set_xlabel("relative phase φ")

    dt, T, Q = 0.01, 160.0, 0.12
    n = int(T / dt)
    ba_t = np.linspace(1.0, 0.05, n)
    p = np.empty(n)
    p[0] = np.pi
    noise = RNG.standard_normal(n) * np.sqrt(Q * dt)
    for i in range(1, n):
        x = p[i - 1]
        p[i] = x + dt * (-np.sin(x) - 2 * ba_t[i] * np.sin(2 * x)) + noise[i]
    t = np.arange(n) * dt
    b.plot(t, p, color=INK, lw=0.7)
    crit = t[np.argmin(np.abs(ba_t - 0.25))]
    b.axvline(crit, color=GREY, ls="--", lw=1)
    b.text(crit - 3, 2 * np.pi + 1.3, "b/a = 0.25: anti-phase\nstops being an attractor", ha="right", va="top",
           fontsize=8.5, color=GREY)
    b.set_yticks([0, np.pi, 2 * np.pi])
    b.set_yticklabels(["0 (in-phase)", "π (anti-phase)", "2π (in-phase)"])
    b.set_ylim(-1.2, 2 * np.pi + 1.4)
    b.set_xticks([])
    b.set_xlabel("time; movement frequency rising steadily →")
    b.set_title("(b) Simulated relative phase, with noise: fluctuations grow before the switch\n"
                "(made-up parameters, not data)", fontsize=10)
    save(fig, "hkb.svg")


def population_field():
    th = np.linspace(0, 360, 721)
    pref = np.arange(0, 360, 30) + 7
    planned = 120.0

    def tuning(theta, p):
        return np.clip(20 + 25 * np.cos(np.deg2rad(theta - p)), 0, None)

    rates = np.clip(tuning(planned, pref) + RNG.normal(0, 3, len(pref)), 0, None)
    fig, axes = plt.subplots(1, 3, figsize=(14, 3.7))
    a, b, c = axes
    cmap = plt.get_cmap("twilight")
    for i, p in enumerate(pref):
        a.plot(th, tuning(th, p), color=cmap(i / len(pref)), lw=1.4)
    a.set_title("(a) Each neuron's tuning curve:\nits firing rate for each reach direction", fontsize=10)
    a.set_xlabel("reach direction (degrees)")
    a.set_ylabel("firing rate (spikes/s)")
    b.bar(pref, rates, width=14, color=[cmap(i / len(pref)) for i in range(len(pref))], ec=INK)
    b.axvline(planned, color=RED, ls="--", lw=1)
    b.text(planned + 4, rates.max() * 1.02, "planned reach", color=RED, fontsize=9)
    b.set_title("(b) Their firing rates right now,\nplotted at each neuron's preferred direction", fontsize=10)
    b.set_xlabel("preferred direction (degrees)")
    act = np.zeros_like(th)
    for p, r in zip(pref, rates):
        bump = np.exp(-0.5 * (((th - p + 180) % 360 - 180) / 30) ** 2)
        act += r * bump
    act /= act.max()
    c.plot(th, act, color=PURPLE, lw=2.2)
    c.fill_between(th, act, color=PURPLE, alpha=0.15)
    c.axvline(planned, color=RED, ls="--", lw=1)
    c.set_title("(c) The population's activation over\nthe feature dimension: a peak", fontsize=10)
    c.set_xlabel("reach direction x (degrees)")
    c.set_ylabel("activation u(x) (normalized)")
    for ax in axes:
        ax.set_xlim(0, 360)
        ax.set_xticks([0, 90, 180, 270, 360])
    fig.suptitle("From single neurons to a field (simulated neurons, made-up numbers)", fontsize=11)
    fig.subplots_adjust(top=0.78, wspace=0.3)
    save(fig, "population-to-field.svg")


def field_equation():
    fig = plt.figure(figsize=(12.5, 2.9))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.set_axis_off()
    seq = [
        (r"$\tau\,\dot{u}(x,t)$", "rate of change\n(scaled by the\ntime constant τ)", GREY),
        (r"$=$", None, None),
        (r"$-u(x,t)$", "relaxation:\npulls activation\nback to rest", BLUE),
        (r"$+$", None, None),
        (r"$h$", "resting\nlevel\n(negative)", TEAL),
        (r"$+$", None, None),
        (r"$s(x,t)$", "input from the\nsenses or from\nother fields", ORANGE),
        (r"$+$", None, None),
        (r"$\int w(x-x^{\prime})\,\sigma(u(x^{\prime},t))\,dx^{\prime}$",
         "interaction: each above-threshold site\nexcites near neighbours and inhibits\ndistant ones (local excitation,\nlateral inhibition)", PURPLE),
        (r"$+$", None, None),
        (r"$\mathrm{noise}$", "noise", RED),
    ]
    renderer = fig.canvas.get_renderer()
    x = 0.015
    for tex, label, col in seq:
        kw = dict(fontsize=21, va="center", ha="left")
        if col:
            kw["bbox"] = dict(boxstyle="round,pad=0.35", fc=col, ec=col, alpha=0.22)
        t = ax.text(x, 0.72, tex, **kw)
        bb = t.get_window_extent(renderer).transformed(ax.transData.inverted())
        if label:
            cx = (bb.x0 + bb.x1) / 2
            ax.annotate(label, xy=(cx, bb.y0 - 0.06), xytext=(cx, 0.2), ha="center", va="center", fontsize=9.5,
                        color=INK, arrowprops=dict(arrowstyle="->", color=col if col != GREY else INK, lw=1.4))
        x = bb.x1 + (0.022 if col else 0.012)
    save(fig, "field-equation.svg")


def relaxation():
    t = np.linspace(0, 5, 300)
    h = -3.0
    fig, ax = plt.subplots(figsize=(7.5, 3.8))
    for u0 in (3, 1, -1, -5, -8):
        ax.plot(t, h + (u0 - h) * np.exp(-t), color=BLUE, lw=1.8)
    ax.axhline(h, color=TEAL, ls="--", lw=1.4)
    ax.text(5, h + 0.25, "resting level h", ha="right", color=TEAL, fontsize=9.5)
    ax.axhline(0, color=GREY, lw=0.8)
    ax.text(5, 0.2, "threshold (u = 0)", ha="right", color=GREY, fontsize=9)
    u0 = 3
    ax.plot([1, 1], [h, h + (u0 - h) * np.exp(-1)], color=GREY, ls=":", lw=1)
    ax.annotate("after one τ, the gap to h\nhas shrunk to 37%", xy=(1, h + (u0 - h) * np.exp(-1)), xytext=(1.6, 2.0),
                fontsize=9, arrowprops=dict(arrowstyle="->", color=GREY))
    ax.set_xlabel("time (in units of τ)")
    ax.set_ylabel("activation u")
    ax.set_title(r"$\tau\dot{u} = -u + h$ relaxes to $h$ from any start: $u(t) = h + (u_0 - h)\,e^{-t/\tau}$",
                 fontsize=10.5)
    save(fig, "relaxation.svg")


def sigmoid_kernel():
    fig, (a, b) = plt.subplots(1, 2, figsize=(12, 3.7))
    u = np.linspace(-4, 4, 400)
    for beta, ls in [(1, ":"), (4, "-"), (20, "--")]:
        a.plot(u, 1 / (1 + np.exp(-beta * u)), color=INK, ls=ls, lw=1.8, label=f"β = {beta}")
    a.axvline(0, color=GREY, lw=0.8)
    a.text(0.1, 0.05, "threshold", color=GREY, fontsize=9)
    a.set_xlabel("activation u")
    a.set_ylabel("output σ(u)")
    a.legend(frameon=False, fontsize=9)
    a.set_title(r"(a) The sigmoid $\sigma(u) = 1/(1+e^{-\beta u})$: off below threshold, on above", fontsize=10)
    d = np.linspace(-60, 60, 600)
    w = 3.0 * np.exp(-0.5 * (d / 6) ** 2) - 1.2 * np.exp(-0.5 * (d / 18) ** 2) - 0.15
    b.plot(d, w, color=PURPLE, lw=2)
    b.axhline(0, color=GREY, lw=0.8)
    b.fill_between(d, w, 0, where=w > 0, color=GREEN, alpha=0.2)
    b.fill_between(d, w, 0, where=w < 0, color=RED, alpha=0.2)
    b.text(8, 1.3, "near: excite", ha="left", color=GREEN, fontsize=9.5)
    b.text(32, -1.0, "farther: inhibit", ha="center", color=RED, fontsize=9.5)
    b.set_ylim(-1.15, 1.9)
    b.set_xlabel("distance in feature space, x − x′")
    b.set_ylabel("interaction w")
    b.set_title("(b) A 'Mexican hat' kernel: difference of Gaussians,\nplus weak global inhibition (made-up values)",
                fontsize=10)
    save(fig, "sigmoid-kernel.svg")


def a_not_b():
    """A one-dimensional field on a B trial, with a memory trace at A. Made-up parameters."""
    x = np.linspace(-90, 90, 181)
    dxg = x[1] - x[0]
    A, B = -30.0, 30.0

    def g(c, s):
        return np.exp(-0.5 * ((x - c) / s) ** 2)

    def run(c_exc, seed):
        rng = np.random.default_rng(seed)
        d = x[:, None] - x[None, :]
        W = (c_exc * np.exp(-0.5 * (d / 6) ** 2) - 0.6 * np.exp(-0.5 * (d / 20) ** 2) - 1.0) * dxg / 10
        tau, dt, h = 20.0, 1.0, -5.0
        T = 2600
        u = np.full_like(x, h)
        hist = np.empty((T, len(x)))
        task = 1.5 * (g(A, 8) + g(B, 8))
        trace = 2.2 * g(A, 8)
        for k in range(T):
            s = task + trace
            if 100 <= k < 400:
                s = s + 5.0 * g(B, 8)  # the toy is hidden at B
            boost = 3.2 if k >= 2100 else 0.0  # the infant is allowed to reach
            f = 1 / (1 + np.exp(-4 * u))
            u = u + dt / tau * (-u + h + boost + s + W @ f) + np.sqrt(dt) / tau * 0.4 * rng.standard_normal(len(x))
            hist[k] = u
        return hist

    young, old = run(2.5, 3), run(9.0, 3)
    fig, axes = plt.subplots(1, 2, figsize=(13, 4.6), sharey=True)
    for ax, hist, title in [(axes[0], young, "(a) Weaker interaction ('younger')"),
                            (axes[1], old, "(b) Stronger interaction ('older')")]:
        im = ax.imshow(hist.T, aspect="auto", origin="lower", extent=(0, hist.shape[0], x[0], x[-1]),
                       cmap="RdBu_r", vmin=-8, vmax=8)
        for xv in (100, 400, 2100):
            ax.axvline(xv, color=INK, ls=":", lw=1)
        for xc, lab in [(250, "toy\nhidden\nat B"), (1250, "delay"), (2350, "reach")]:
            ax.text(xc, 86, lab, fontsize=8.5, va="top", ha="center",
                    bbox=dict(fc="white", ec="none", alpha=0.75, pad=1))
        ax.set_yticks([A, B])
        ax.set_yticklabels(["A", "B"])
        ax.set_xticks([])
        ax.set_xlabel("time →")
        end = hist[-1]
        won = "A" if end[np.argmin(abs(x - A))] > end[np.argmin(abs(x - B))] else "B"
        ax.set_title(f"{title}: reaches to {won}", fontsize=10)
    axes[0].set_ylabel("reach direction x")
    fig.colorbar(im, ax=axes, label="activation u", shrink=0.85)
    fig.suptitle("The A-not-B error in a dynamic field, on a B trial after several A trials "
                 "(simulated, made-up parameters)", fontsize=11)
    save(fig, "a-not-b.svg")
    return young, old, x


# ---------------------------------------------------------------------------------------------
# Part 5
# ---------------------------------------------------------------------------------------------

THEORY_FC = {"DFT": "#dbe7f5", "RSP": "#fbe3cf", "NGST": "#dcefdf", "plant": "#e9e9e9", None: "white"}
THEORY_EC = {"DFT": BLUE, "RSP": ORANGE, "NGST": GREEN, "plant": GREY, None: INK}


def _block(ax, cx, cy, w, h, title, sub="", theory=None, fs=10.5):
    ax.add_patch(FancyBboxPatch((cx - w / 2, cy - h / 2), w, h, boxstyle="round,pad=0,rounding_size=0.12",
                                fc=THEORY_FC[theory], ec=THEORY_EC[theory], lw=1.4, zorder=3))
    if sub:
        ax.text(cx, cy + h / 2 - 0.16, title, fontsize=fs, weight="bold", ha="center", va="top", zorder=4)
        nt = title.count("\n") + 1
        ax.text(cx, cy + h / 2 - 0.22 - 0.3 * nt, sub, fontsize=fs - 2, ha="center", va="top", zorder=4,
                linespacing=1.25)
    else:
        ax.text(cx, cy, title, fontsize=fs, weight="bold", ha="center", va="center", zorder=4)


def _junction(ax, cx, cy, sym, r=0.28):
    ax.add_patch(Circle((cx, cy), r, fc="white", ec=INK, lw=1.3, zorder=3))
    ax.text(cx, cy - 0.02, sym, fontsize=13, ha="center", va="center", zorder=4)


def _wire(ax, pts, label=None, at=0, dx=0.0, dy=0.15, ha="center", va="bottom", dashed=False, color=INK,
          head=True, fs=9, rot=0):
    """A signal path through the given points, with an arrowhead on the last segment."""
    ls = (0, (4, 3)) if dashed else "-"
    for p, q in zip(pts[:-2], pts[1:-1]):
        ax.plot([p[0], q[0]], [p[1], q[1]], color=color, lw=1.4, ls=ls, zorder=2, solid_capstyle="round")
    p, q = pts[-2], pts[-1]
    if head:
        ax.annotate("", xy=q, xytext=p, zorder=2,
                    arrowprops=dict(arrowstyle="-|>", color=color, lw=1.4, ls=ls, mutation_scale=13,
                                    shrinkA=0, shrinkB=0))
    else:
        ax.plot([p[0], q[0]], [p[1], q[1]], color=color, lw=1.4, ls=ls, zorder=2)
    if label:
        a, b = pts[at], pts[at + 1]
        ax.text((a[0] + b[0]) / 2 + dx, (a[1] + b[1]) / 2 + dy, label, fontsize=fs, ha=ha, va=va,
                style="italic", rotation=rot, zorder=4, color="#333333")


def _chain_diagram(L, fname, title):
    """The synthesis as a signal chain. L holds the text of each block."""
    fig, ax = plt.subplots(figsize=(15, 9.6))
    blank_axes(ax)
    ax.set_xlim(-0.2, 16.6)
    ax.set_ylim(-0.75, 9.3)
    # the two loops
    ax.add_patch(FancyBboxPatch((0.0, 3.45), 16.4, 3.75, boxstyle="round,pad=0,rounding_size=0.2",
                                fc="#f7f7f7", ec="none", zorder=0))
    ax.add_patch(FancyBboxPatch((4.2, 0.3), 12.2, 2.95, boxstyle="round,pad=0,rounding_size=0.2",
                                fc="#fbf6e6", ec="none", zorder=0))
    ax.text(16.25, 7.02, "Fast loop: every movement, milliseconds to seconds", fontsize=10, ha="right", va="top",
            color="#555555", weight="bold")
    ax.text(4.4, 0.42, "Slow loop: summed over many movements, days to weeks", fontsize=10, ha="left",
            va="bottom", color="#8a6d1f", weight="bold")
    ax.text(-0.1, 9.2, title, fontsize=12.5, weight="bold", ha="left", va="top")

    J1, J2, J3 = (3.2, 5.6), (14.7, 5.6), (10.6, 1.45)
    # top inputs
    _block(ax, 3.2, 7.95, 2.9, 0.95, *L["drive"])
    _block(ax, 6.4, 7.95, 3.1, 0.95, *L["maturation"])
    _wire(ax, [(3.2, 7.47), (J1[0], J1[1] + 0.28)])
    _wire(ax, [(6.4, 7.47), (6.4, 6.45)], dashed=True)
    # fast loop
    _block(ax, 1.25, 5.6, 2.1, 1.25, *L["noise"], theory="NGST")
    _junction(ax, *J1, "+")
    _block(ax, 6.4, 5.6, 2.9, 1.7, *L["motor"], theory="DFT")
    _block(ax, 9.95, 5.6, 2.5, 1.7, *L["plant"], theory="plant")
    _block(ax, 12.85, 5.6, 2.3, 1.7, *L["sense"], theory="DFT")
    _junction(ax, *J2, "Σ")
    _block(ax, 12.85, 4.15, 2.3, 1.05, *L["pred"], theory="RSP")
    _wire(ax, [(2.3, 5.6), (J1[0] - 0.28, 5.6)])
    _wire(ax, [(J1[0] + 0.28, 5.6), (4.95, 5.6)])
    _wire(ax, [(7.85, 5.6), (8.7, 5.6)], L["w_cmd"], dy=0.12)
    _wire(ax, [(11.2, 5.6), (11.7, 5.6)], L["w_sensors"], dy=-0.12, va="top", fs=8.5)
    _wire(ax, [(14.0, 5.6), (J2[0] - 0.28, 5.6)])
    ax.text(J2[0] - 0.42, 5.82, "+", fontsize=11, ha="center", va="center")
    # efference copy
    ax.add_patch(Circle((8.25, 5.6), 0.05, fc=INK, ec=INK, zorder=4))
    _wire(ax, [(8.25, 5.6), (8.25, 4.3), (11.7, 4.3)], "efference copy", at=1, dy=0.08)
    _wire(ax, [(14.0, 4.4), (J2[0], 4.4), (J2[0], J2[1] - 0.28)])
    ax.text(J2[0] + 0.22, 5.12, "−", fontsize=13, ha="center", va="center")
    # error out, to value, and back to train the forward model
    _wire(ax, [(J2[0] + 0.28, 5.6), (16.0, 5.6), (16.0, 1.45), (15.25, 1.45)], "prediction error e(t)",
          at=1, dx=0.12, dy=0.0, ha="left", va="center", rot=90)
    ax.add_patch(Circle((16.0, 3.9), 0.05, fc=INK, ec=INK, zorder=4))
    _wire(ax, [(16.0, 3.9), (14.0, 3.9)], "trains", dy=-0.32, dashed=True)
    # slow loop
    _block(ax, 14.0, 1.45, 2.5, 1.2, *L["value"], theory="RSP")
    _junction(ax, *J3, "×")
    _block(ax, 10.6, 3.0, 2.4, 0.9, *L["elig"], theory="NGST")
    _block(ax, 6.5, 1.45, 3.1, 1.2, *L["trace"], theory="NGST")
    _wire(ax, [(12.75, 1.45), (J3[0] + 0.28, 1.45)], "value v(t)", dy=0.1)
    _wire(ax, [(6.4, 4.75), (6.4, 3.0), (9.4, 3.0)], "activity σ(u)", at=1, dy=0.08)
    _wire(ax, [(10.6, 2.55), (J3[0], J3[1] + 0.28)])
    _wire(ax, [(J3[0] - 0.28, 1.45), (8.05, 1.45)])
    _wire(ax, [(4.95, 1.45), (J1[0], 1.45), (J1[0], J1[1] - 0.28)], "preshaping", at=1, dx=-0.12, dy=0,
          ha="right", va="center", rot=90)
    # legend
    for i, (k, t) in enumerate((("DFT", "DFT: fields"), ("RSP", "RSP: prediction and value"),
                                ("NGST", "NGST: variation and selection"), ("plant", "the body and the world"))):
        x = 0.1 + i * 4.1
        ax.add_patch(FancyBboxPatch((x, -0.62), 0.45, 0.3, boxstyle="round,pad=0,rounding_size=0.05",
                                    fc=THEORY_FC[k], ec=THEORY_EC[k], lw=1.2))
        ax.text(x + 0.6, -0.47, t, fontsize=9.5, va="center")
    save(fig, fname)


def synthesis_chain():
    _chain_diagram({
        "drive": ("Drive", "whether to act at all"),
        "maturation": ("Maturation", "slow change in the field's\nown parameters, with age"),
        "noise": ("Noise", "dither: makes the\nsystem explore"),
        "motor": ("Motor field", "the controller:\na peak is a command"),
        "plant": ("Plant", "the body and\nthe world"),
        "sense": ("Sensory field", "what was\nsensed"),
        "pred": ("Prediction field", "forward model: what\nshould be sensed"),
        "value": ("Value", "high when the\nerror is small"),
        "elig": ("Eligibility trace", "holds recent activity"),
        "trace": ("Memory traces", "make rewarded\ncommands easier"),
        "w_cmd": "command",
        "w_sensors": "sensors",
    }, "synthesis-chain.svg", "The synthesis as a signal chain")


def feeding_chain():
    _chain_diagram({
        "drive": ("Hunger + nipple", "boost: hunger, and a\nnipple sensed in the mouth"),
        "maturation": ("Maturation", "kernels strengthen with\nage, fed or not"),
        "noise": ("Noise", "varied strength\nand timing"),
        "motor": ("Suck and swallow\nfields", "vacuum strength;\nwhere in the breath\nto swallow"),
        "plant": ("Rhythm generators,\nmouth and milk", "brainstem rhythms for\nsuck, swallow, breathe;\ntongue, airway"),
        "sense": ("Sensory fields", "pressure, milk\nin the throat,\nairflow"),
        "pred": ("Prediction fields", "the pressure, bolus\nand airflow expected"),
        "value": ("Value", "high when feeding\nfelt as expected"),
        "elig": ("Eligibility trace", "the last suck or swallow"),
        "trace": ("Memory traces", "strengths and timings\nthat paid off"),
        "w_cmd": "command",
        "w_sensors": "sensors",
    }, "feeding-chain.svg", "The same chain, set up for feeding")


def swallow_field():
    """Schematic: the swallow-timing field over the breathing cycle, early, with practice, and mature."""
    rng = np.random.default_rng(4)
    x = np.linspace(0, 1, 400)
    insp_end = 0.4
    breath = np.where(x < insp_end, np.sin(np.pi / 2 * x / insp_end),
                      np.cos(np.pi / 2 * (x - insp_end) / (1 - insp_end)))
    circ = lambda d: np.minimum(np.abs(d), 1 - np.abs(d))
    bump = lambda c, s: np.exp(-0.5 * (circ(x - c) / s) ** 2)
    smooth = lambda n: np.convolve(n, np.ones(25) / 25, mode="same")
    stages = [
        ("Early: the first feeds", -1.2 + 0.35 * bump(0.7, 0.18) + 0.9 * smooth(rng.normal(0, 3.0, x.size)), 3.0),
        ("With practice", -2.0 + 1.6 * bump(insp_end, 0.1) + 0.6 * bump(0.7, 0.15)
         + 0.5 * smooth(rng.normal(0, 3.0, x.size)), 5.0),
        ("Mature", -3.0 + 4.2 * bump(insp_end, 0.05) + 0.25 * smooth(rng.normal(0, 3.0, x.size)), 8.0),
    ]
    fig, axs = plt.subplots(4, 1, figsize=(10, 9.6), sharex=True, gridspec_kw=dict(height_ratios=[0.7, 1, 1, 1]))
    ax = axs[0]
    ax.fill_between(x, 0, breath, color=FLUID, lw=0)
    ax.plot(x, breath, color=BLUE, lw=2)
    ax.axvline(insp_end, color=GREY, lw=1, ls=(0, (3, 3)))
    ax.text(0.2, 0.35, "breathing in", ha="center", fontsize=10)
    ax.text(0.7, 0.35, "breathing out", ha="center", fontsize=10)
    ax.text(insp_end + 0.01, 1.08, "end of inspiration", fontsize=9.5, color="#555555", va="bottom")
    ax.set_ylim(0, 1.3)
    ax.set_yticks([])
    ax.set_ylabel("lung\nvolume", fontsize=10)
    ax.set_title("Where in the breathing cycle swallows fall: the swallow-timing field as it develops\n"
                 "(schematic, made-up values)", fontsize=11.5)
    for ax, (name, u, beta) in zip(axs[1:], stages):
        p = np.exp(beta * u)
        p /= p.sum()
        sw = rng.choice(x, size=40, p=p) + rng.normal(0, 0.006, 40)
        ax.axhline(0, color=GREY, lw=1, ls=(0, (4, 3)))
        ax.axvline(insp_end, color=GREY, lw=1, ls=(0, (3, 3)))
        ax.fill_between(x, 0, u, where=u > 0, color=PURPLE, alpha=0.25, lw=0)
        ax.plot(x, u, color=PURPLE, lw=2)
        ax.plot(sw % 1, np.full(sw.size, -3.55), "|", color=INK, ms=11, mew=1.3)
        ax.set_ylim(-3.9, 1.6)
        ax.set_yticks([0])
        ax.set_yticklabels(["threshold"], fontsize=9)
        ax.text(0.005, 1.45, name, fontsize=11, weight="bold", va="top")
    axs[1].text(0.995, -3.3, "each tick is one swallow", fontsize=9, ha="right", va="bottom", color="#555555")
    axs[-1].set_xlim(0, 1)
    axs[-1].set_xticks([0, 0.25, 0.5, 0.75, 1])
    axs[-1].set_xticklabels(["0", "1/4", "1/2", "3/4", "1"])
    axs[-1].set_xlabel("phase of the breathing cycle (the field's feature dimension, which wraps around)")
    fig.tight_layout()
    save(fig, "swallow-field.svg")


if __name__ == "__main__":
    french_flag()
    turing_gif()
    zygote_to_embryo()
    germ_layers()
    neural_induction()
    neurulation()
    neural_tube_patterning()
    neuronal_migration()
    neuron_motility()
    synapse_pruning()
    landscape_pitchfork()
    hkb()
    population_field()
    field_equation()
    relaxation()
    sigmoid_kernel()
    a_not_b()
    synthesis_chain()
    feeding_chain()
    swallow_field()
