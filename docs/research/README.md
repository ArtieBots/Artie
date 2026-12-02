# Research Plan

[Research requirements](../requirements/research/README.md) | [Research roadmap (contributing)](../contributing/research-roadmap.md)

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

**TODO**: Once the engineering requirements have been met for the project, the project's research steps begin, which involve running the developed robot through findings-reproducing experiments and through novel experiments that lead us to supporting a particular theory of human development or which show off a particular engineering contribution.

## IDs

| Prefix | Layer | Example |
|---|---|---|
| `F-A`, `F-V`, `F-M`, ... | Finding, by modality | `F-V5` |
| `T-A`, `T-V`, `T-M`, `T-I`, ... | Theory, by modality (`I`: intrinsic motivation) | `T-M2` |
| `R` | Robotics reference | `R2` |
| `P` | Project | `P1` |

IDs are never reused or renumbered.
