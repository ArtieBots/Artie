# Research Projects

[Research plan](../README.md)

A project is a piece of research Artie actually does. It draws on the
[findings](../../requirements/research/README.md), [theories](../theories.md) and
[robotics references](../robotics.md), usually across more than one modality, and it is where
those turn into engineering work on the robot, and then later into experiments done with the
new version of the robot.

## Roadmap

This is the current roadmap for Artie research projects. Each project
builds on the ones before it in terms of the robot's physical capabilities,
so this roadmap is roughly the order the projects can happen in. The order is not set in stone
and the projects themselves are only ideas until there is an agreed-upon proposal in place.

| ID | Project | Builds on | Purpose | Status |
|----|---------|-----------|---------|--------|
| [P1](./P1-oral-cavity.md) | **Oral cavity**: reproduce [BabyBot's](../robotics.md#r2-babybot) oral cavity and its feeding behaviours | - | Some of the first abilities of a newborn center around feeding. A soft tongue will be needed for speech, and it can be used to study theories of motor development. | Under review |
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

**TODO**: Update this to match what we've landed on for format in the P1 project file.

Each project is a file named `P<n>-<short-name>.md`, that follows the following template:

| Section | Contents |
|---|---|
| **Summary** | The goal. |
| **Type** | Reproduce, Engineer, and/or Theory. |
| **Status** | Idea, Proposed, Active, Done, or Dropped. |
| **Targets** | The findings (`F-…`) it aims to reproduce. |
| **Theories** | The theories (`T-…`) it tests or builds on. |
| **Builds on** | Robotics references (`R…`), other references, and earlier projects. |
| **Engineering requirements** | New requirements for the Artie project and for the Artie in question. |
| **Outputs** | What it produces: hardware, software, data, papers. |
| **Leads to** | Projects that depend on it. |
| **Open questions** | Decisions still to be made. |
