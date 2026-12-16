# Citations

[Back to Contributing](../../CONTRIBUTING.md) | [Research plan](./README.md)

Every paper the Artie docs refer to has one entry in [references.bib](./references.bib), and is cited in
the docs in one form, made from that entry. [citations.py](./citations.py) writes the citation for you and
checks that every citation in `docs/` still matches its entry; CI runs the check on every pull request.

## The citation form

```
Surname et al. (Year), *Title*. DOI [doi](https://doi.org/doi) (`key`)
```

For example:

> Qureshi et al. (2002), *Changes in rhythmic suckle feeding patterns in term infants in the first month of life*. DOI [10.1111/j.1469-8749.2002.tb00256.x](https://doi.org/10.1111/j.1469-8749.2002.tb00256.x) (`qureshi-suckle`)

- **Authors:** the first author's surname for one author, both surnames joined by "and" for two
  ("Vice and Gewolb"), and the first surname followed by "et al." for three or more.
- **Title:** as it is in references.bib, in italics. It ends with a period unless it already ends in
  a question mark or exclamation mark.
- **Link:** the DOI, linked through doi.org. A paper with no DOI links to its most stable page instead
  (JSTOR, a report server), shown without `https://`.
- **Key:** the paper's key in references.bib, in backticks and parentheses.

The journal, volume and pages are not in the citation: they are in references.bib. Anything said about
the paper (that it is a review, a conference abstract, open access) goes after the citation, as in
``(`lacquaniti-locomotion`), a review.``

Don't type a citation by hand. Print it:

```bash
python docs/research/citations.py qureshi-suckle
```

### Full citations and short references

Give the full citation where a paper is introduced: a finding's **Source** field, a reading list, a
reference list, or the first time a section's notes mention it. After that, a short reference is enough:
"Qureshi et al. (2002)", optionally with its key, "Qureshi et al. (`qureshi-suckle`)", as in a table.
The check only compares full citations (a key right after a link) with references.bib; for a short
reference with a key, it checks that the key exists.

## Keys

A key is the first author's surname and one or two words of the title, in lower case and joined by
hyphens: `qureshi-suckle`, `vice-respiratory`, `haddersalgra-early`. Drop accents, spaces and hyphens
inside the surname (`limaalvarez-head`). Keys are never renamed once they merge into main, since
issues, notes and other documents refer to them, so the few older keys that don't follow this pattern
(`dft-habituation`, `fathers-1999`) stay as they are.

## references.bib

One entry per paper, in the section of the file for the document that first cites it. An entry needs
an author, a title, a year, and a DOI (or, if the paper has none, a URL). Keep the venue (journal,
book or proceedings), volume, number and pages too, but nothing else: no abstracts, keywords, access
dates or file paths. Copies of papers are never kept in this repository.

## Adding a paper from Zotero

Zotero's own BibTeX export is all you need; the
[Better BibTeX](https://retorque.re/zotero-better-bibtex/) plugin works too.

1. **Pin the key.** Add a line to the item's *Extra* field:

   ```
   Citation Key: qureshi-suckle
   ```

   Zotero's BibTeX export, and Better BibTeX, use this as the entry's key, so the item exports with the
   same key every time. Without it, Zotero makes one up (`qureshi_changes_2002`). Recent versions of
   Zotero move the line out of *Extra* into the item's own citation key field when the item is saved,
   so don't be surprised when it disappears from *Extra*: the export still uses it.

2. **Export it as BibTeX** to a file outside the repository, with Zotero's *Export Item...* (or
   *Export Collection...*, for several at once), format *BibTeX*.

3. **Clean it up:**

   ```bash
   python docs/research/citations.py --from-zotero path/to/exported.bib
   ```

   This prints each entry with only the fields we keep, followed by the citation to use in the docs.
   It warns about any entry whose key doesn't have the form above (step 1 was skipped).

4. **Paste the entry** into references.bib, in the right section, and use the printed citation in the
   docs.

5. **Check:**

   ```bash
   python docs/research/citations.py --check
   ```

   It fails if an entry is missing a field or shares a DOI with another, or if a citation in the docs
   names a key that isn't in references.bib or doesn't read exactly as `citations.py` would write it.
   If you changed a finding's **Source**, also regenerate the
   [research timeline](../requirements/research/README.md#timeline), which shows it.

No Zotero? Write the entry by hand from the paper's DOI (Crossref's metadata, at
`https://api.crossref.org/works/<doi>`, has everything an entry needs), and do steps 3 to 5 the same way.
