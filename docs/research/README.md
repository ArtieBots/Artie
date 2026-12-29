# Research Plan

[Back to Contributing](../../CONTRIBUTING.md) | [Forward to Research Requirements](../requirements/research/README.md)

This is the starting point for people who want to do significant work towards extending our understanding of human cognitive development or the field of robotics with the Artie Project. It explains how Artie's research is organized and how it gets done.

We are looking for contributors to join the "Lab" (it's just us, working on this in our own time, in a remote, distributed fashion). If you think you can be a significant help with:

* reviewing literature,
* editing papers and documentation,
* implementing features,
* designing experiments, or
* doing data analysis,

then please, get in touch!

## The Four Layers

Artie's research is organized in four layers:

1. **Findings**: What a human infant can do at a particular age, as found by robust developmental psychology studies. These are the [research requirements](../requirements/research/README.md) of the Artie Project. Artie meets one of these by reproducing the research finding. When Artie meets all of them, he is a "real boy".
1. **Theories**: When we reproduce *findings* in Artie, we try to do it in the robot in as similar a manner as how humans do it. Of course, we usually do not know how humans do it - that's where *theories* come in. We survey the developmental psychology research and find various competing theories, then we use those theories to determine how Artie should do it. We keep theory literature [in its own document](./theories.md).
1. **Robotics references**: As we implement theories in Artie (so that we can recreate findings), we often find ourselves doing difficult or even novel robotics/engineering tasks. When that happens, it makes sense to review the literature first. Robotics references we have found that may be helpful in the Artie Project can be found [in their own document](./robotics.md).
1. **Projects**: The final document to touch on is the [Projects Roadmap](./projects/README.md). This document describes the various research projects that have been proposed or accomplished, and the format a typical Artie *project* should take. How a project decides whether a mechanism reproduces what infants do is described in the [research process](./research-process.md).

Every paper we track for the various layers is cited by DOI, with an entry in [references.bib](./references.bib), in the form described in [Citations](./citations.md). Copies of papers are not kept in this repository, since that would constitute redistribution, which most publishers aren't a big fan of.

Throughout the Artie documentation, you will see references to requirements (engineering requirements and research ones - i.e., *findings*), specific papers, and projects. These references are given as IDs that start with *F-* for *findings*, *T-* for *theories*, *R-* for *robotics*, and *P-* for *projects*.

| Prefix | Layer | Example |
|---|---|---|
| `F-A`, `F-V`, `F-M`, ... | Finding, by modality (`A`uditory, `V`isual, `M`otor, `I`ntrinsic motivation) | `F-V5` |
| `T-A`, `T-V`, `T-M`, `T-I`, ... | Theory, by modality (`A`uditory, `V`isual, `M`otor, `I`ntrinsic motivation) | `T-M2` |
| `R` | Robotics reference | `R2` |
| `P` | Project | `P1` |

IDs are never reused or renumbered once published into the repo's main branch.

## How the layers connect

```
findings (F-…)  ──┐
theories (T-…)  ──┼──>  project (P…)  ──>  engineering requirements  ──>  hardware and code
robotics (R…)   ──┘     e.g. P1 oral       e.g. Artie00 mechanical
                        cavity             and electrical requirements
```

A *project* has two halves. The first is engineering: the requirements it adds are met, and the robot gains whatever capabilities the project needs. The second is research, and it starts once the engineering is done:

1. **Reproducing findings.** The robot is run through experiments that follow the paradigms of the *findings* the project targets, and its results are compared with the infant data. Whether it meets a finding, and how plausible its mechanism is, is decided by a *plausibility protocol* written and frozen before any of those experiments run - see the [research process](./research-process.md) and, for an example, [P1's protocol](./projects/P1-oral-cavity.md#p1-bp1-plausibility-protocol-for-f-m2).
2. **New experiments.** The robot is used in novel experiments: ones that provide evidence for one theory of development over another, or that show off the project's engineering contribution, etc.

The project's outputs are listed in its [project file](./projects/README.md#project-format).

## How research gets done

Each project is a step on the [roadmap](./projects/README.md#roadmap), and goes through four steps:

1. **Propose a project.** Open an issue describing it. Once approved, write it up as a project file following the [project format](./projects/README.md#project-format), and open a PR into this repo with that file and any supporting files it needs.
2. **Review it.** The proposal is discussed and refined in the PR until there is an agreed-upon plan. Its status moves from *Idea* to *Under review* along the way, and to *Active* once the plan is agreed on and the PR is ready to merge. This PR only contains the project plan and supporting files - not the actual implementation!
3. **Implement it.** The two halves discussed above: first the engineering, then the research. The experiments themselves are kept, as versioned code and instructions, in [ArtieExperiments](https://github.com/ArtieBots/ArtieExperiments). The engineering should be done on a branch with PRs along the way as you see fit. The research results are kept on a branch until their final disposition can be determined (publish, no publish; worth keeping in main, not worth keeping).
4. **Compile the results, and potentially publish.** The results are judged against the *plausibility protocol* the project froze beforehand, recorded in the project file, and written up. It's at this point the final PR would be issued for this project, to appropriately archive whatever research findings.

[Back to Contributing](../../CONTRIBUTING.md) | [Forward to Research Requirements](../requirements/research/README.md)
