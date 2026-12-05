# Research Requirements

[Back to Research Plan](../../research/README.md) | [Forward to Research Protocol](../../research/research-protocol.md) | [All requirements](../README.md)

The research requirements are what a human can do at a particular age, as shown by robust
experimental procedures. Artie meets one when he reproduces that ability, which is verifed
as an AND of the following three criteria:
    - The same behavior
    - The same developmental stage
    - The same kind of experimental paradigm/methodology

Together they describe "being human" as a set of things that can be tested.

Note that there is an additional axis of interest that can be used to break ties: if we have
two implementations that both meet all three of those criteria, which do we use? The answer
is the one that is most *biologically plausible*: loosely, the one that is closer to the
suspected biological mechanism. Meeting a finding (the three criteria above) shows a mechanism is
*possible*; the [research protocol](../../research/research-protocol.md) also requires it to be shown
statistically equivalent to the human data, on experiments it was not tuned on, without breaking
known biological constraints. [Biological plausibility](../../research/biological-plausibility.md)
then makes the tie-breaker precise, by scoring one mechanism against another.

They are grouped by modality, because almost every finding is about one: what an infant hears,
sees, or does with its body. A finding that spans modalities lives with the one it is mostly
about and is cross-referenced from the others.

| File | Modality | IDs |
|---|---|---|
| [Auditory](./auditory.md) | Hearing, voice and language perception | F-A |
| [Visual](./visual.md) | Vision, faces, motion and objects | F-V |
| [Motor](./motor.md) | Movement, posture, reaching, feeding, facial movement | F-M |

Modalities not covered yet, such as touch, proprioception, smell and taste, get a file when they
get their first finding.

The theories that try to explain these findings, and the robotics work that could help reproduce
them, are in the [research plan](../../research/README.md), along with the projects that work on
them.

## IDs

Every finding has a stable ID: `F-` (finding), a modality letter, and a number - for example
`F-V5`. IDs are never reused or renumbered, so that projects, issues and papers can refer to them.
Theories are `T-…` and robotics references `R…`, in the research plan.

## Entry format

Each finding is a section headed by its ID and a short statement, followed by:

| Field | Meaning |
|---|---|
| **Finding** | What the infant can do, as the source claims it. |
| **Age** | The developmental stage it applies to. |
| **Source** | The paper, with its DOI and its key in [references.bib](../../research/references.bib). |
| **Paradigm** | The experimental procedure that shows it (preferential looking, habituation, point-light display, etc.) An Artie experiment reproduces this to prove Artie is no different than a human with respect to this finding. |
| **Reproduced when** | What an Artie would have to do in that paradigm to count as meeting the requirement. Typically this is just achieve a particular biological plausibility score when running enough Artie instances through the research paradigm described by the paper. |
| **Notes** | Anything else: related papers, caveats, etc. |

## Timeline

[timeline.html](./timeline.html) plots every finding at the developmental age it describes, from early
gestation to the first months after birth, with a filter by modality, zoom, and details for each
finding. It is a standalone page: GitHub shows it as source, so open it in a browser (download it, or
view it from a local checkout).

It is generated from the findings in this folder by [make_timeline.py](./make_timeline.py), using each
finding's **Age** field. After adding or editing findings, regenerate it:

```bash
python docs/requirements/research/make_timeline.py
```

The script lists where it placed each finding, and warns about any Age field it cannot place. Keep Age
fields specific - "33-36 weeks' gestation", "2-5 days", "3 months" - so that they can be plotted.
