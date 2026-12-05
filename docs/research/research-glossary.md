# Research Glossary

[Back to Research Process](./research-process.md) | [Forward to Research Outcomes](./research-outcomes.md) | [Research plan](./README.md)

In Artie research, we have technical terms that may not match the usual way they are used. You should familiarize yourself with the following definitions.

## Definitions

### Mechanism, Implementation, and Free Choices

A **mechanism** is a set of inputs, state variables, parameters, and rules for updating the state, which unambiguously produces observables for testing.

A **theory** is almost always less specific than that. Turning a theory into a mechanism requires **free choices**: values and details the theory doesn't specify. **Every free choice must be listed in the protocol**, for two reasons:

- Finding where a theory is underspecified is a result in its own right.
- If the mechanism fails, the failure says something about the theory only if it cannot be blamed on a free choice. That has to be argued, and the list is where the argument starts.

A **free parameter** is a free choice that is *tuned* on data. Each one should be listed with the experiments it was tuned on.

> Key takeaway: a *mechanism* is the concrete implementation of a *theory*.

### System, Boundary, and Substrate

The **system under study** is the part of the infant the *mechanism* claims to explain: for example, the oral motor system's coordination of sucking and swallowing.

Its **boundary** is set by what crosses it in an experiment: the inputs the experimenter controls (stimuli, a nipple's flow rate, a perturbation) and the outputs that are measured (sucks, pressures, head turns, looking time). Everything inside the boundary is what the mechanism is responsible for. Everything outside it is held as similar as practical between the infant and Artie, and is listed as part of the [protocol](./research-process.md#the-process), since it is where the two set-ups can differ without the mechanism being at fault. See the diagram below.

```mermaid
flowchart LR
    IN["<b>Inputs</b><br/>controlled by the experimenter<br/><i>nipple flow rate, stimuli,<br/>perturbations</i>"]

    subgraph INFANT["Infant: inside the boundary"]
        SI["<b>System under study</b><br/>oral motor coordination of<br/>sucking and swallowing"]
    end

    subgraph ARTIE["Artie: inside the boundary"]
        SA["<b>Mechanism M</b><br/>e.g. a sucking controller,<br/>on its substrate"]
    end

    OI["<b>Outputs</b><br/>measured<br/><i>sucks, pressures,<br/>swallow timing</i>"]
    OA["<b>Outputs</b><br/>measured the same way"]
    CMP{"Compared"}

    OUT["<b>Outside the boundary</b><br/>held as similar as practical,<br/>and listed in the protocol<br/><i>bottle and nipple, milk, posture,<br/>feeding schedule, handling</i>"]

    IN --> SI --> OI --> CMP
    IN --> SA --> OA --> CMP
    OUT -. same for both .-> INFANT
    OUT -. same for both .-> ARTIE

    style INFANT stroke-dasharray: 6 4
    style ARTIE stroke-dasharray: 6 4
```

*The same inputs go into the infant and into Artie, and the same outputs are measured from both. The dashed boxes are the boundary. What happens inside those boxes is the mechanism's responsibility. Differences outside them are differences in the set-up, so the protocol should keep them as alike as possible and record them.*

The **substrate** is what the mechanism runs on: the physical robot (*in robo*), a simulation (*in silico*), or in the human organism (*in vivo*).

### Observables and Level of Abstraction

An **observable** is anything measured (and perhaps more precisely, anything that is *measurable*). Every observable is tagged with the **level of abstraction** it measures:

| Level | Measures | Examples |
|-------|----------|----------|
| **B** - Behavior | What the whole organism does | Looking time, head turn, suck rate, which stimulus is preferred |
| **P** - Physiology | How the body does it | Intraoral pressure, tongue kinematics, breathing/swallow timing, muscle group activation (e.g., EMG) |
| **N** - Neural systems | What populations of neurons and supporting cells do | EEG/MEG, fMRI, population firing |
| **C** - Cellular | What single cells do | Spike times, membrane potentials |
| **M** - Molecular | What happens below the cell | Receptor kinetics, ion channel conductances |

Of course, these are arbitrary choices. They have been chosen based on how people have typically organized the study of organisms, and they do a decent job of forming mostly independent layers. It is necessary to specify a level because mechanisms may differ on the level at which they attempt to model a human. We could further extend this to the behavior of populations (genetic drift, sociology, etc.) or downards all the way to quantum field theory, but both directions seem out of scope for Artie, at least until someone argues otherwise.

A mechanism has a **claimed level**, which is the deepest level its state variables are written at. After experimentation, the mechanism is also given a **verified level** for each experiment, which is the level at which the observables were evaluated. We claim biological plausibility only at verified levels.

An interesting (albeit entirely theoretical) research tack would be to try to remove the arbitrary-ness from the levels. See for example, Barnett and Seth's (2023) *dynamical independence*: a coarse-graining of a system is a genuine macroscopic level when it evolves on its own, without needing to know about the microscopic level underneath. They give a way to search for such coarse-grainings in data. Related information-theoretic measures of when a macroscopic description does better than a microscopic one are *causal emergence* (Hoel, Albantakis & Tononi, 2013) and its multivariate extension (Rosas et al., 2020). Applied to Artie, these could test whether a level like *C* (cellular) or *N* (neural) corresponds to a real macroscopic process in a mechanism, rather than being a label we just assign it.

### Experiments and the benchmark

An **experiment** is exactly what you think it is: a rigorously controlled research procedure for testing a hypothesis. With regards to Artie, we typically refer to experiments in the context of *[findings](../requirements/research/README.md)*, in which case, we specifically mean the testable part of the finding: its paradigm, the stimuli, the measurement procedure, the exclusion rules, and the **primary outcomes**, which are the statistics the human study reports (for example, a mean increase in sucking rate during novel stimuli, compared with baseline).

A **benchmark** is a versioned list of *experiments*. When we report results, we name the benchmark version we used for scientific rigor/repeatability.

*Experiments*, *benchmarks*, and the machine-readable half of each *[protocol](./research-process.md#the-process)* are kept as versioned code and instructions in [ArtieExperiments](https://github.com/ArtieBots/ArtieExperiments), so that they can be found, reused by later projects, and re-run on the same Artie that a publication was based on. Each run produces a **result bundle** that pins the release manifest, the hardware
manifest, the protocol, the benchmark and every experiment version. Its [specification](https://github.com/ArtieBots/ArtieExperiments/blob/main/docs/specifications/Experiments.md) gives the formats and the versioning rules.

### Individuals

An **individual** is one independent realization of the system under study:

- **Human:** one subject.
- **Artie:** one complete developmental run from the declared initial state (for example, a controller learning to suck from scratch), with its own random seed and, where the protocol calls for it, its own draw of the parameters that represent individual differences.

Testing the same *trained/tuned* controller ten times gives ten *measurements of one individual*, not ten individuals. It's the same as testing the same human ten times. Treating them as ten would be pseudoreplication (Hurlbert, 1984), and it would make every comparison look more statistically certain than it is (since there would be less variance between each run than there should be).

Physical robots are scarce, so a robot "individual" can be a re-run of development on the same hardware, *provided the learned state is reset*. Hardware differences between physical robots, and wear on one robot over time, should be recorded if noticed, since they are an extra source of variance that isn't expected.

[Back to Research Process](./research-process.md) | [Forward to Research Outcomes](./research-outcomes.md) | [Research plan](./README.md)
