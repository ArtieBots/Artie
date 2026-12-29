"""Format and check the citations in the Artie docs against references.bib.

Every paper is cited in the docs in one form, made from its entry in references.bib:

    Surname et al. (Year), *Title*. DOI [doi](https://doi.org/doi) (`key`)

See citations.md, next to this file, for the convention. Run from anywhere:

    python docs/research/citations.py KEY [KEY ...]     print the citation for each key
    python docs/research/citations.py --from-zotero FILE
                                                       clean up a BibTeX file exported from Zotero
                                                       and print each entry ready for references.bib
    python docs/research/citations.py --check          check references.bib and every citation in docs/

With --check it writes nothing, and exits with an error if an entry is incomplete or duplicated, or if
a citation in the docs names a key that isn't in references.bib or doesn't read exactly as this script
would write it (CI runs this). Only the standard library is used.
"""
import pathlib
import re
import sys
import urllib.parse

HERE = pathlib.Path(__file__).resolve().parent
BIB = HERE / "references.bib"
DOCS = HERE.parent

# The fields kept from an entry, in the order they are written. Anything else (abstract, keywords,
# file paths, access dates, ...) is dropped by --from-zotero.
FIELDS = ["author", "title", "journal", "booktitle", "publisher", "institution", "number", "volume",
          "pages", "year", "doi", "url", "note"]
# An entry with a DOI keeps a URL only when the DOI isn't enough; Zotero adds one to most entries.
URL_ONLY_WITHOUT_DOI = True

# The accents BibTeX writes as commands, as Zotero exports them.
ACCENTS = {"'": "\u0301", "`": "\u0300", '"': "\u0308", "^": "\u0302", "~": "\u0303", "c": "\u0327",
           "=": "\u0304", ".": "\u0307", "u": "\u0306", "v": "\u030c", "H": "\u030b", "k": "\u0328"}
LETTERS = {"o": "\u00f8", "O": "\u00d8", "aa": "\u00e5", "AA": "\u00c5", "ss": "\u00df", "ae": "\u00e6",
           "AE": "\u00c6", "l": "\u0142", "L": "\u0141", "i": "i"}

ENTRY = re.compile(r"@(\w+)\s*\{\s*([^,\s]+)\s*,(.*?)\n\}", re.S)
KEY = r"[a-z][a-z0-9]*(?:-[a-z0-9]+)+"
CITED_KEY = re.compile(r"\(`(" + KEY + r")`\)")
# What comes just before the key in a full citation: its link, "[...](...) ".
LINKED = re.compile(r"\]\((?:[^()\s]|\([^()\s]*\))+\) $")


def parse(text):
    """Return {key: (type, {field: value})}, in file order, with the raw field values."""
    entries = {}
    for kind, key, body in ENTRY.findall(text):
        fields, i = {}, 0
        for m in re.finditer(r"(\w+)\s*=\s*", body):
            if m.start() < i:
                continue
            j = m.end()
            if body[j] == "{":
                depth, k = 0, j
                while True:
                    depth += {"{": 1, "}": -1}.get(body[k], 0)
                    if depth == 0:
                        break
                    k += 1
                value, i = body[j + 1:k], k + 1
            else:
                end = re.match(r"[^,\n]*", body[j:]).end()
                value, i = body[j:j + end].strip(), j + end
            fields[m[1].lower()] = value
        entries.setdefault(key, []).append((kind.lower(), fields))
    return entries


def plain(tex):
    """TeX to plain text: accents to Unicode, braces and commands removed, dashes to Unicode dashes."""
    s = re.sub(r"\\([a-zA-Z]+)\{([^{}]*)\}", lambda m: m[2] if m[1] not in ACCENTS else m[0], tex)
    s = re.sub(r"\{?\\([" + re.escape("'`\"^~=.") + r"])\s*\{?([a-zA-Z])\}?\}?",
               lambda m: m[2] + ACCENTS[m[1]], s)
    s = re.sub(r"\{?\\([cuvHk])\s*\{([a-zA-Z])\}\}?", lambda m: m[2] + ACCENTS[m[1]], s)
    s = re.sub(r"\{?\\(aa|AA|ss|ae|AE|o|O|l|L|i)\b\s*\}?", lambda m: LETTERS[m[1]], s)
    s = s.replace("\\&", "&").replace("\\%", "%").replace("\\_", "_").replace("\\$", "$")
    s = s.replace("{", "").replace("}", "").replace("---", "\u2014").replace("--", "\u2013")
    import unicodedata
    return unicodedata.normalize("NFC", re.sub(r"\s+", " ", s).strip())


def split_authors(field):
    """Split a BibTeX author field on top-level ' and '."""
    names, depth, start = [], 0, 0
    for i, ch in enumerate(field):
        depth += {"{": 1, "}": -1}.get(ch, 0)
        if depth == 0 and field.startswith(" and ", i):
            names.append(field[start:i])
            start = i + 5
    names.append(field[start:])
    return [n.strip() for n in names if n.strip()]


def surname(name):
    """The family name of one BibTeX name: 'Family, Given', 'Given Family', or '{Organization}'."""
    if name.startswith("{") and name.endswith("}"):
        return plain(name)
    if "," in name:
        return plain(name.split(",")[0])
    words = name.split()
    # Lower-case particles ('van der', 'de') belong to the family name.
    i = len(words) - 1
    while i > 0 and words[i - 1][:1].islower():
        i -= 1
    return plain(" ".join(words[i:]))


def authors_short(field):
    names = [surname(n) for n in split_authors(field)]
    if len(names) == 1:
        return names[0]
    if len(names) == 2:
        return f"{names[0]} and {names[1]}"
    return f"{names[0]} et al."


def link(fields):
    if fields.get("doi"):
        doi = fields["doi"]
        return f"DOI [{doi}](https://doi.org/{urllib.parse.quote(doi, safe='/:;()-._')})"
    url = fields["url"]
    shown = re.sub(r"^https?://(www\.)?", "", url)
    return f"[{shown}]({url})"


def citation(key, entries):
    """The one citation form for key."""
    kind, f = entries[key][0]
    title = plain(f["title"])
    end = "" if title[-1:] in "?!." else "."
    return f"{authors_short(f['author'])} ({f['year']}), *{title}*{end} {link(f)} (`{key}`)"


def check():
    text = BIB.read_text(encoding="utf-8")
    entries = parse(text)
    errors = []
    dois = {}
    for key, found in entries.items():
        if len(found) > 1:
            errors.append(f"references.bib: {key} is defined {len(found)} times")
        kind, f = found[0]
        if not re.fullmatch(KEY, key):
            errors.append(f"references.bib: {key} is not a key of the form firstauthor-shortword")
        missing = [x for x in ("author", "title", "year") if not f.get(x)] + ([] if f.get("doi") or f.get("url") else ["doi or url"])
        if missing:
            errors.append(f"references.bib: {key} has no {', '.join(missing)}")
        if f.get("doi"):
            d = f["doi"].lower()
            if d in dois:
                errors.append(f"references.bib: {key} and {dois[d]} have the same DOI")
            dois[d] = key
    for path in sorted(DOCS.rglob("*.md")):
        lines = path.read_text(encoding="utf-8").splitlines()
        for n, line in enumerate(lines, 1):
            for m in CITED_KEY.finditer(line):
                key = m[1]
                where = f"{path.relative_to(DOCS.parent).as_posix()}:{n}"
                if key not in entries:
                    errors.append(f"{where}: `{key}` is not in references.bib")
                    continue
                want = citation(key, entries)
                # A full citation ends in its link; a short reference ("Koren et al. (`koren-tongue`)")
                # only has to name a key that exists.
                if LINKED.search(line[:m.start()]) and not line[:m.end()].endswith(want):
                    errors.append(f"{where}: the citation of {key} should read:\n    {want}")
    for e in errors:
        print(e)
    if errors:
        print(f"\n{len(errors)} problem(s). See docs/research/citations.md.")
        return 1
    print(f"OK: {len(entries)} entries in references.bib, and every citation in docs/ matches them.")
    return 0


def from_zotero(path):
    """Print each entry of a Zotero BibTeX export with only the fields Artie keeps."""
    entries = parse(pathlib.Path(path).read_text(encoding="utf-8"))
    for key, found in entries.items():
        kind, f = found[0]
        if f.get("doi") and URL_ONLY_WITHOUT_DOI:
            f.pop("url", None)
        # Zotero wraps words it thinks are proper nouns or acronyms in braces; they only matter
        # to LaTeX, and make the file harder to read.
        f["title"] = re.sub(r"\{([^{}\\]*)\}", r"\1", f["title"])
        keep = [(x, f[x]) for x in FIELDS if f.get(x)]
        width = max(len(x) for x, _ in keep)
        print(f"@{kind}{{{key},")
        print(",\n".join(f"  {x.ljust(width)} = {{{v}}}" for x, v in keep))
        print("}\n")
        if not re.fullmatch(KEY, key):
            print(f"% {key}: give it a key of the form firstauthor-shortword (see citations.md)\n")
            continue
        print(f"% Cite it as: {citation(key, {key: [(kind, f)]})}\n")


def main(argv):
    if argv[:1] == ["--check"]:
        return check()
    if argv[:1] == ["--from-zotero"] and len(argv) == 2:
        from_zotero(argv[1])
        return 0
    if not argv or argv[0].startswith("-"):
        print(__doc__)
        return 2
    entries = parse(BIB.read_text(encoding="utf-8"))
    status = 0
    for key in argv:
        if key in entries:
            print(citation(key, entries))
        else:
            print(f"{key} is not in references.bib", file=sys.stderr)
            status = 1
    return status


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv[1:]))
