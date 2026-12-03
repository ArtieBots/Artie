# Research Plan

[Back to Research Roadmap](../contributing/research-roadmap.md) | [Forward to Research Requirements](../requirements/research/README.md)

Artie's research is organized in four layers:

| Layer | What it is | Organized by | Where |
|---|---|---|---|
| **Findings** | What a human infant can do at a particular age, as found by robust developmental psychology studies. These are the [research requirements](../requirements/research/README.md): Artie meets one by reproducing it. When Artie meets all of them, he is a "real boy". | Modality | [`docs/requirements/research/`](../requirements/research/README.md) |
| **Theories** | Theories of development that try to explain the findings, and papers for or against them. Some of the work we do with Artie is to provide evidence for one theory or another. | Modality, plus cross-cutting theories | [Theories](./theories.md) |
| **Robotics references** | Robotics and engineering work that could help reproduce a finding. | Topic | [Robotics references](./robotics.md) |
| **Projects** | The research Artie actually does. A project draws on all three layers above, usually across several modalities. | Timeline | [Projects](./projects/README.md) |

How a project decides whether a mechanism is biologically plausible, and whether one mechanism is
more plausible than another, is described in [Biological plausibility](./biological-plausibility.md).

Every paper is cited by DOI, with an entry in [references.bib](./references.bib). Copies of papers
are not kept in this repository, since that would constitute redistribution, which most publishers aren't a big fan of.

## How the layers connect

```
findings (F-…)  ──┐
theories (T-…)  ──┼──>  project (P…)  ──>  engineering requirements  ──>  hardware and code
robotics (R…)   ──┘     e.g. P1 oral       e.g. Artie00 mechanical
                        cavity             and electrical requirements
```

A project has two halves. The first is engineering: the requirements it adds are met, and the robot
gains whatever the project needs. The second is research, and it starts once the engineering is done:

1. **Reproducing findings.** The robot is run through experiments that follow the paradigms of the
   findings the project targets, and its results are compared with the infant data. Whether it
   meets a finding, and how plausible its mechanism is, is decided by a plausibility protocol written
   and frozen before any of those experiments run - see [Biological plausibility](./biological-plausibility.md)
   and, for an example, [P1's protocol](./projects/P1-oral-cavity.md#p1-bp1-plausibility-protocol-for-f-m2).
2. **New experiments.** Experiments of the project's own design: ones that provide evidence for
   one theory of development over another, or that show off the project's engineering contribution.

The project's outputs - findings reproduced, engineering delivered, research results and
publications - are listed in its [project file](./projects/README.md#project-format).

## IDs

| Prefix | Layer | Example |
|---|---|---|
| `F-A`, `F-V`, `F-M`, ... | Finding, by modality | `F-V5` |
| `T-A`, `T-V`, `T-M`, `T-I`, ... | Theory, by modality (`I`: intrinsic motivation) | `T-M2` |
| `R` | Robotics reference | `R2` |
| `P` | Project | `P1` |

IDs are never reused or renumbered.
