# Research Requirements

[Back to Research Plan](../../research/README.md) | [Forward to Research Process](../../research/research-process.md) | [All requirements](../README.md)

The research requirements for the Artie Project are what a human can do at a particular age, as shown by robust experimental procedures. Artie meets one of these requirements when he reproduces that ability, which is verifed as an AND of the following three criteria:

* The same *behavior* as found in the research
* At the same *developmental stage* as described in the research
* Proven through the same *(experimental) methodology*

Together they describe "being human" as a set of specific things that can be tested. And importantly, they are intuitive: **a robot is a human when someone can no longer design an experiment that can tell the two apart.** The Artie Project attempts to do that one developmental milestone at a time.

Note that there is an additional axis of interest: if we have two implementations that both meet all three of the above criteria, which do we use? The answer is the one that is most *biologically plausible* - loosely, the one that is closer to the suspected biological mechanism. Meeting a finding (the three criteria above) shows a proposed mechanism is *possible*, not that it is the way that it works in biology; [biological plausibility](../../research/research-outcomes.md#claim-4-more-plausible-than) is how we tell which of two proposed mechanisms is a better fit for our end goal of no discernable difference between our robot and a human.

The research requirements are grouped by modality - it is easiest to meet a *finding*'s requirement if it is as simple as possible, which means most of the literature we use for research requirements (findings) is single modality (auditory system, visual system, motor system, etc.). A finding that spans modalities lives with the one it is mostly about and is cross-referenced from the others as necessary.

| File | Modality | IDs |
|---|---|---|
| [Auditory](./auditory.md) | Hearing, voice, and language perception | F-A |
| [Visual](./visual.md) | Vision, faces, motion, and objects | F-V |
| [Motor](./motor.md) | Movement, posture, reaching, feeding, facial movement | F-M |

Modalities that have not been covered yet, such as touch, proprioception, smell, and taste, will get a file when they
get their first finding.

## Findings

The term *finding* (especially when italicized) in our repos often refer to this idea of a *research requirement* - a thing that must be replicated by the robot for it to be considered human.

A big help to the Artie Project is simply collecting findings from the dev psych literature and putting it on the timeline. If you want to open a PR that just does that, please do! Note that we strongly prefer open access journal articles, as we currently do not have university affiliation, so procuring closed full-text articles typically means either making a trip to a local university or emailing the authors.

## IDs

Every *finding* has a stable ID: `F-` (finding), a modality letter, and a number - for example
`F-V5`. IDs are never reused or renumbered once they merge into main, so they can be considered stable identifiers for projects, issues and documents to refer to them. Theories are `T-…` and robotics references `R…`.

## Entry format

Each *finding* is a section headed by its ID and a short statement, followed by:

* **Finding**: What the infant can do, according to the souce.
* **Age**: The developmental stage (ideally given in months). See [timeline](#timeline) below.
* **Source**: The source (typically an academic paper, but any citable, authoritative source is acceptable), with an entry in [references.bib](../../research/references.bib), cited as described in [Citations](../../research/citations.md).
* **Paradigm**: The experimental procedure used in the source to provide evidence for the claim. An Artie robot meets this finding (research requirement) when the robot is run through the same experimental setup and the results show statistical equivalence with the subjects in the source experiment. See the [Research Process](../../research/research-process.md).
* **Reproduced when**: What an Artie robot has to do to count as having met the finding (the research requirement). Again, typically this is just running the Artie through the same experimental procedure as described in the paper and showing statistical equivalence.
* **Notes**: Any notes, useful thoughts/things to follow up on, related papers, caveats, etc.

### Headline findings

When a file collects many findings about the same ability, group them under a *headline finding*: the overarching thing that the findings add up to, such as "infants learn to breathe, suck, and swallow in combination". The [motor findings](./motor.md) are grouped this way. A group is a section with:

* A heading that names the ability, without an ID (`## Breathing, sucking and swallowing`).
* **Headline**: The headline finding, in one sentence.
* A table of its findings.
* The findings themselves, in the format above, one heading level down (`### F-M2: ...`).

A headline finding is a summary, not a research requirement: it has no ID, and Artie meets it by meeting the findings under it. Findings keep their IDs, and links to them keep working, when they move into a group.

## Timeline

[timeline.html](./timeline.html) plots the findings at the developmental ages they describe, from early gestation to the first months after birth, with a filter by modality, zoom, and details for each row. [Headline findings](#headline-findings) get one row each, spanning the ages of all the findings under them; a finding that isn't in a group gets its own. It is a standalone page: GitHub shows it as source, so open it in a browser (download it, or view it from a local checkout). Ideally we will host the Artie docs on a website at some point, so when that happens, this would just live as part of that website.

It is generated from the findings in this folder by [make_timeline.py](./make_timeline.py), using each finding's **Age** field, along with the static snapshot below ([timeline.svg](./timeline.svg)). After adding or editing findings, regenerate both:

```bash
python docs/requirements/research/make_timeline.py
```

The script lists where it placed each row, and warns about any Age field it cannot place. **Try to keep Age fields specific - "33-36 weeks' gestation", "2-5 days", "3 months" - so that they can be plotted by this tool.**

CI runs the script with `--check`, and fails if either file is out of date or a finding's Age field can't be placed, so remember to regenerate and commit them along with the findings.

![Timeline of the research findings by developmental age](./timeline.svg)

[Back to Research Plan](../../research/README.md) | [Forward to Research Process](../../research/research-process.md) | [All requirements](../README.md)
