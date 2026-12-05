# Research Projects

[Back to Research Outcomes](../research-outcomes.md) | [Back to Contributing](../../../CONTRIBUTING.md) | [Research plan](../README.md)

A **project** is a piece of research done as part of the overarching Artie Project. It draws on the [findings](../../requirements/research/README.md), [theories](../theories.md), and [robotics references](../robotics.md), usually across more than one modality, and it is where those turn into engineering work on the robot, and then later into experiments done with the new version of the robot.

## Roadmap

This is the current roadmap for Artie research projects. Each project builds on the ones before it in terms of the robot's physical capabilities, so this roadmap is roughly the order the projects can happen in. The order is not set in stone and the projects themselves are only ideas until there is an agreed-upon proposal in place.

| ID | Project | Builds on | Purpose | Status |
|----|---------|-----------|---------|--------|
| [P1](./P1-oral-cavity.md) | **Oral cavity**: reproduce [BabyBot's](../robotics.md#r2-babybot) oral cavity and its feeding behaviors | - | Some of the first abilities of a newborn center around feeding. A soft tongue will be needed for speech, and it can be used to study theories of motor development. | Under review |
| P2 | **Facial muscles**: implement a face like in [robotics R3](../robotics.md#r3-human-robot-facial-coexpression) | P1 | Design of face and cranium of the robot needs to happen early in the roadmap and this extends our soft tongue's manufacturing and control methods to more muscles, allowing for refinements of the process. Lips allow for preferential sucking paradigm. | Idea |
| P3 | **Vocal tract**: implement a vocal tract that can be used for physical speech synthesis | P1, P2 | Extends our motor development findings and mechanisms to phonation, which is a foundational skill in newborns. | Idea |
| P4 | **Neck and shoulders**: implement a neck and shoulders. | P1, P2 | Allows greater exercise of motor theories and allows our Artie to participate in preferential looking paradigms. | Idea |

## Project types

A project has one or more of these types:

| Type | The project | Mostly draws on |
|---|---|---|
| **Reproduce** | Reproduces a human ability in the robot, meeting one or more [findings](../../requirements/research/README.md) | [Findings](../../requirements/research/README.md) |
| **Engineer** | Builds something Artie needs that does not exist yet. Advances robotics or engineering | [Robotics references](../robotics.md) |
| **Theory** | Analyzes or tests a theory of development, using the robot as the experimental subject | [Theories](../theories.md) |

## Project format

Each project is a file named `P<n>-<short-name>.md`, with the sections below.
[P1](./P1-oral-cavity.md) is the worked example.

| Section | Contents |
|---|---|
| **Summary** | What the project seeks to do, as a short list of goals. |
| **Status** | *Idea*, *Under review*, *Active*, *Done*, or *Dropped*, with a line on where it stands. |
| **Outputs** | Three tables, one for each [project type](#project-types) the project has (omit a table the project has no deliverables for):<br>- **Findings deliverables** (Reproduce): each finding (`F-…`) the robot will reproduce - finding, explanation, verification method.<br>- **Engineering deliverables** (Engineer): what the Artie Framework and the Artie will be capable of - deliverable, explanation, verification method.<br>- **Research deliverables** (Theory): what the project contributes to research, including the theories (`T-…`) it tests - deliverable, explanation, publication. A short paragraph before the table describes the intended publication. |
| **Literature that feeds into this project** | Robotics references (`R…`), findings and theories it draws on, other references, and the literature still to be reviewed. |
| **Changes to engineering requirements** | The changes the project needs in each component's requirements, grouped by requirements file. |
| **Implementation plan** | The phases the work happens in, in order. |
| **Projects this one unlocks** | A table of the projects that depend on it, and why each needs it. |
| **Open questions** | Decisions still to be made. |
| **Appendix 1: Verification methodologies** | The verification methods in full detail, including a [plausibility protocol](../research-process.md#the-process) for each finding or theory the research deliverables test (in P1, `P1-BP1`). |
| **Appendix 2: Implementation details** | A scratch space for proposing implementation details and narrowing them down to a plan. |

[Back to Research Outcomes](../research-outcomes.md) | [Back to Contributing](../../../CONTRIBUTING.md) | [Research plan](../README.md)
