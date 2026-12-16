# Contributing

Thank you for your interest in contributing to the Artie project! We welcome contributions to help improve and expand the capabilities of Artie Framework, so long as they align with the project's vision (or especially if they fix bugs :D)

## Vision

So what is the vision?

**Artie Framework** seeks to be a reliable and easy-to-use robotics platform for citizen scientists and professional researchers alike, particularly for the field of developmental robotics.

**Artie00** seeks to be a fully open source, 3D-printable robot that is as affordable as possible, while still being easy to use and extend. The 00 means that it represents a human infant that is 0 months old. Future Arties might be Artie03 (3-month old), Artie06 (6-month old), etc. Each Artie's main purpose is for data collection and testing developmental robotics theories, but a side effect of this is that Artie can also be used for education and hobbyist robotics.

The so-called "north star" is that one day we will build a robot that is indistinguishable from a human infant in terms of its learning and development. There is obviously a long way to go before we reach that point, but every contribution that helps us get closer to that goal is welcome!

To that end, we have compiled a list of requirements for Artie in two flavors:
* Engineering requirements (indexed and with a glossary in [Artie Requirements](./docs/requirements/README.md)). These are the more traditional software and hardware requirements:
  - [Driver Requirements](./docs/requirements/driver-requirements.md) - The requirements for the SBC driver layer
  - [Firmware Requirements](./docs/requirements/firmware-requirements.md) - The requirements for the MCU firmware layer, including the bootloader
  - [Yocto Image Requirements](./docs/requirements/yocto-image-requirements.md) - The requirements for the operating system images on the SBCs
  - [Library Requirements](https://github.com/ArtieBots/ArDK/blob/main/docs/requirements/library-requirements.md) - The requirements for ArDK's CAN library, firmware libraries, software libraries, and base images
  - [Chart Requirements](https://github.com/ArtieBots/ArtieTool/blob/main/docs/requirements/chart-requirements.md) - The requirements for the platform services deployed by ArDK's base Helm Chart
  - [Artie Tool Requirements](https://github.com/ArtieBots/ArtieTool/blob/main/docs/requirements/artie-tool-requirements.md) - The requirements for Artie Tool, the command line tool for building, testing, deploying, and monitoring Arties
  - [Artie Workbench Requirements](https://github.com/ArtieBots/ArtieWorkbench/blob/main/docs/requirements/artie-workbench-requirements.md) - The requirements for Artie Workbench, the graphical application for administering Arties
  - [Artie CLI Requirements](https://github.com/ArtieBots/ArtieCLI/blob/main/docs/requirements/artie-cli-requirements.md) - The requirements for Artie CLI, the command line interface to a running Artie
  - [Simulator Requirements](./docs/requirements/simulator-requirements.md) - The requirements for the Artie Simulator, a simulated 3D environment for testing Artie without a physical robot
  - [Artie00 Electrical Requirements](https://github.com/ArtieBots/Artie00/blob/main/docs/requirements/electronic-design-requirements.md) - The requirements for Artie00's electronics
  - [Artie00 Mechanical Requirements](https://github.com/ArtieBots/Artie00/blob/main/docs/requirements/mechanical-design-requirements.md) - The requirements for Artie00's mechanical design
* Research requirements (indexed in [Research Requirements](./docs/requirements/research/README.md)). These are unlike your typical engineering requirements documents. They consist of a list of developmental biology and psychology research findings that provide a snapshot at different timepoints in human development with links to the original research papers. If Artie replicates these findings, he meets the requirements of being human:
  - [Auditory Requirements](./docs/requirements/research/auditory.md)
  - [Motor Requirements](./docs/requirements/research/motor.md)
  - [Visual Requirements](./docs/requirements/research/visual.md)

## Contribution Philosophy

Broadly, there are a few classes of contributions:

* **Bug fixing:** always welcome! If you have a bug that you would like to fix (or if you just have a bug), please open an issue on the appropriate repository, put your repro steps, symptoms, and (if you know one) cause in the issue.
* **Artie Framework Extension:** If you want to extend Artie Framework in a way that you think would be helpful, please open an issue and discuss with repo owners before pouring your heart and soul into a code change that we might not accept. Open the issue in this repo if you are unsure of exactly where the code would land or if it would span more than one repo, otherwise open the issue on the repo where the code would land.
* **Research Contributions:** If you would like to contribute to the research (and get your name on a publication), see the [Research Plan](https://github.com/ArtieBots/Artie/blob/main/docs/research/README.md). No PhD required - you just need to be able to follow along, (and an academic background is helpful, especially in something like robotics, psychology, biology, or linguistics).

## AI Policy

We adopt the same philosophy as many other OSS repositories. In particular, our policy
is taken (with some modifications) **verbatim from Numpy** (see here: [Numpy 2.5 AI Policy](https://numpy.org/doc/stable/dev/ai_policy.html)).

"AI" herein refers to generative AI tools like large language models (LLMs) that can generate, edit, and review software code, create and manipulate images, or generate human-like communication.

**Responsibility**
You are responsible for any code you submit to Artie repositories, regardless of whether it was manually written or generated by AI. You must understand and be able to explain the code you submit as well as the existing related code. It is not acceptable to submit a patch that you cannot understand and explain yourself. In explaining your contribution, do not use AI to automatically generate comments, pull request descriptions, or issue descriptions. Commit descriptions are fine (AI is usually better at this than humans, to be honest), but the final PR needs to be at least heavily edited by a human so that it sounds like a person, not an AI. See below for our policy on AI translation systems.

**Disclosure**
No disclosure for AI tools is necessary - everyone uses them nowadays; we don't care which one was used, just that you understand the results and that no copyright is violated.

**Code Quality**
Contributors are expected to submit code that meets Artie's standards. We will reject pull requests that we deem to be "AI slop". Do not waste developers' time by submitting code that doesn't meet our standards.

**Copyright**
All code in Artie is released under the MIT copyright license (except where otherwise noted - in particular Yocto images). Contributors to Artie license their code under the same license when it is included in Artie's version control repositories. That means contributors must own the copyright of any code submitted to Artie or must include the MIT compatible open source license(s) associated with the submitted code in the patch. Code generated by AI may infringe on copyright and it is the submitter’s responsibility to not infringe. We reserve the right to reject any pull requests, AI-generated or not, where the copyright is in question.

**Communication**
When interacting with developers (forums, discussions, issues, pull requests, etc.) do not use AI to speak for you *at all*. Translation systems are good enough that you can feel fine with submitting text in your native language. If the developers want to chat with a chatbot, they can do so themselves. Human-to-human communication is essential for an open source community to thrive.

**AI Agents**
The use of an AI agent that writes code and then submits a pull request autonomously is not permitted. A human must check any generated code and submit a pull request according to the 'Responsibility' section above. Please note that in our Git history, we have contributions that are made almost entirely by Claude, and while that was fine for setting things up, now that we are public, we can't allow AI-only contributions. Humans *must* own the code, or else we descend into agents talking to other agents about features that only agents want.

Again, for reference, our source for this policy is [Numpy's policy](https://numpy.org/doc/stable/dev/ai_policy.html).

## Overall Design Considerations

When contributing to the Artie Project, please keep the following design considerations in mind (these are mostly just good software engineering principles):

- **Affordability**: Strive to keep costs low to make Artie robots accessible to a wider audience.
- **Modularity**: Design components to be easily replaceable and upgradable. Each layer of architecture should know as little about the layers above and below it as possible. That is, interfaces should be well-defined and decoupled. It is hard to know ahead of time what capabilities a future Artie might need, so modularity is key.
- **Extensibility**: Ensure that new features and functionalities can be added without major overhauls to the existing system.
- **Usability**: Prioritize ease of use for both developers and end-users. Clear documentation is important.
- **Open Source**: The licensing model for the Artie Project is MIT for software. Any contributions must be compatible with this license. Hardware is licensed under CERN-OHL-P. Yocto images are licensed as Linux images, with all kinds of licenses for different components, see the [Yocto documentation](https://docs.yoctoproject.org/next/overview-manual/development-environment.html#licensing) for details.

**Important concepts:**

* All Artie Framework software components, especially infrastructure and tooling, are designed to support multiple Artie robot *instances* of potentially different *types* running in parallel. For example, the Artie Tool and Artie Workbench should be able to manage multiple robots (which may not have the same hardware or software configurations) at once (typically by allowing the user to switch between them or choose which one to interact with).
* The Artie ecosystem is composed of multiple layers, each with its own responsibilities and interfaces. This guide will discuss each of these layers in detail. These layers include (from bottom to top):
  - Hardware: circuit boards (PCBs), single board computers (SBCs or 'nodes'), microcontrollers (MCUs), sensors, actuators (which is a term we use for any output device - so displays are also 'actuators'), and the physical 3D-printed structure of the robot.
  - Firmware: MCU firmware
  - Yocto Images: custom embedded Linux images
  - Libraries: shared libraries between software components
  - Drivers: applications that run on the SBCs and interface with hardware
  - Artie CLI: command-line interface for controlling a physical Artie
  - Artie Tool: tool for flashing, testing, building, releasing, etc.
  - Artie Workbench: desktop graphical user interface for controlling and configuring Arties
  - Charts: Helm charts for deploying Artie software
  - Simulator: (doesn't exist yet) simulated environment and simulated Artie for training and testing

## Where the Code Lives

Artie is split across several repositories.

| Repository | Contains | Contributor guide |
|---|---|---|
| **Artie** (this one) | Documentation | this file |
| [ArDK](https://github.com/ArtieBots/ArDK) | `libraries/` - `artie-util` (logging and common code), `artie-i2c`, `artie-gpio`, `artie-can` (CAN bus, C and Python), `artie-service-client` (service discovery, retries, timeouts for in-cluster applications), `artie-tooling` (shared by Artie Tool, Workbench and CLI)<br>`services/` - API server, pub/sub broker, service broker, telemetry<br>`base-image/`, `firmware/libraries/`, `deploy/artie-base/` | [library contributions](https://github.com/ArtieBots/ArDK/blob/main/docs/contributing/library-contributions.md) |
| [ArtieTool](https://github.com/ArtieBots/ArtieTool) | The build system, test harness and deployment tool | [Artie Tool contributions](https://github.com/ArtieBots/ArtieTool/blob/main/docs/contributing/artie-tool-contributions.md), [charts](https://github.com/ArtieBots/ArtieTool/blob/main/docs/contributing/chart-contributions.md), [release process](https://github.com/ArtieBots/ArtieTool/blob/main/docs/contributing/release-process.md) |
| [ArtieWorkbench](https://github.com/ArtieBots/ArtieWorkbench) | The graphical application | [Workbench contributions](https://github.com/ArtieBots/ArtieWorkbench/blob/main/docs/contributing/artie-workbench-contributions.md) |
| [ArtieCLI](https://github.com/ArtieBots/ArtieCLI) | The command line interface to a running Artie | [CLI contributions](https://github.com/ArtieBots/ArtieCLI/blob/main/docs/contributing/artie-cli-contributions.md) |
| [ArtieDaemons](https://github.com/ArtieBots/ArtieDaemons) | k3s host daemons for the admin and compute nodes | - |
| [Artie00](https://github.com/ArtieBots/Artie00) | One specific robot: hardware manifest, BOM, `firmware/`, `drivers/`, `electrical-schematics/`, `deploy/artie00/` | [firmware](https://github.com/ArtieBots/Artie/blob/main/docs/contributing/firmware-contributions.md), [drivers](https://github.com/ArtieBots/Artie/blob/main/docs/contributing/driver-contributions.md), [electronics](https://github.com/ArtieBots/Artie00/blob/main/docs/contributing/electronic-design.md), [mechanical](https://github.com/ArtieBots/Artie00/blob/main/docs/contributing/mechanical-design.md) |

The single board computers' Yocto images live in [artie-controller-node](https://github.com/ArtieBots/artie-controller-node), which Artie Tool clones when building them.

Artie Tool builds across all of these at once. `artie-tool workspace sync` fetches them, and `artie-tool workspace status` shows where each one currently resolves to. See [setting up a development environment](./docs/contributing/development-environment.md).

## Contribution Guide

The contribution documentation comes in two tracks: research and engineering.

### Research track

For research contributions - extending our understanding of human development or robotics, proposing a research project, or extending our reference robot toward a research goal:

1. [Research plan](./docs/research/README.md) - how research works in the Artie Project and how to get involved.
1. [Research requirements](./docs/requirements/research/README.md) - the developmental biology/psychology findings that we have so far gathered for Artie to reproduce on his journey to becoming human.
1. [Research process](./docs/research/research-process.md) - the research methodology most Artie projects follow: how a mechanism is shown to reproduce what infants do, declared in advance
1. [Research glossary](./docs/research/research-glossary.md) - the technical terms Artie research uses, some of which mean something more specific than usual: mechanism, individual, level of abstraction, and so on
1. [Research outcomes](./docs/research/research-outcomes.md) - the kinds of results a project can aim for, and the claims that establish them, up to a technical definition of "more biologically plausible"
1. [Research projects](./docs/research/projects/README.md) - the roadmap of projects, and the format for proposing one.
1. [Citations](./docs/research/citations.md) - the one way papers are cited in the docs, the conventions for references.bib, and how to add a paper from Zotero.

### Engineering track

For contributions to the Artie Framework itself and to our reference robot. Each component's
contribution guide links to that component's engineering requirements.

1. [Release process](https://github.com/ArtieBots/ArtieTool/blob/main/docs/contributing/release-process.md)
1. [Pull request process](./docs/contributing/pull-request-process.md)
1. [Versioning and releases](./docs/contributing/versioning.md)
1. [Overall architecture](./docs/contributing/overall-architecture.md)
1. [Setting up a development environment](./docs/contributing/development-environment.md)
1. [Electronic design contributions](https://github.com/ArtieBots/Artie00/blob/main/docs/contributing/electronic-design.md)
1. [Mechanical design contributions](https://github.com/ArtieBots/Artie00/blob/main/docs/contributing/mechanical-design.md)
1. [Firmware contributions](./docs/contributing/firmware-contributions.md)
1. [Yocto image contributions](./docs/contributing/yocto-image-contributions.md)
1. [Driver contributions](./docs/contributing/driver-contributions.md)
1. [Library contributions](https://github.com/ArtieBots/ArDK/blob/main/docs/contributing/library-contributions.md)
1. [Artie CLI contributions](https://github.com/ArtieBots/ArtieCLI/blob/main/docs/contributing/artie-cli-contributions.md)
1. [Artie Tool contributions](https://github.com/ArtieBots/ArtieTool/blob/main/docs/contributing/artie-tool-contributions.md)
1. [Artie Workbench contributions](https://github.com/ArtieBots/ArtieWorkbench/blob/main/docs/contributing/artie-workbench-contributions.md)
1. [Chart contributions](https://github.com/ArtieBots/ArtieTool/blob/main/docs/contributing/chart-contributions.md)
1. [Simulator contributions](./docs/contributing/simulator-contributions.md)
