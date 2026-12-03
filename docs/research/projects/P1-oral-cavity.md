# P1: Oral Cavity

[Projects](./README.md) | [Research plan](../README.md)

## Summary

This is the first Artie research project. It seeks to:

* Reproduce the oral cavity from the BabyBot paper ([R2](../robotics.md#r2-babybot)),
  improving upon the design's manufacturability, cost, reliability, etc. as necessary
  for Artie's purposes.
* Serve as the first project to make use of the Artie Framework, and thereby exercise
  the code, finding and fixing bugs and rough edges along the way.
* Make use of the robotic tongue to explore theories of motor development, possibly
  even providing supporting evidence for one.

## Status

**Under Review**: This project is under discussion.

## Outputs

**Findings Deliverables**: what Artie00 will be able to do that matches what a human can do, once this project is complete.

| Finding | Explanation | Verification method |
|---|---|---|
| [F-M2](../../requirements/research/motor.md#f-m2-breathing-sucking-and-swallowing): breathe, suck and swallow in combination | Artie00 coordinates sucking and swallowing (and, depending on scope - see open question 1 - breathing) the way a newborn does, and improves that coordination with practice, as preterm infants do. | Instrumented feeding trials: record intraoral pressure, swallow events and (if in scope) breathing, and compute the measures the infant studies report - suck rate, sucks per swallow, how breaths are interleaved with swallows, and the burst/pause pattern. Compare them against [Vice and Gewolb's preterm data](#literature-that-feeds-into-this-project) and [Bamford et al.'s term data](#literature-that-feeds-into-this-project). Repeat across training sessions to show the coordination maturing, rather than only its end state. |
| Further newborn oral findings (TBD) | No other finding in the [research requirements](../../requirements/research/README.md) covers feeding yet. The literature review (below) should add findings for the newborn oral behaviours this project can reproduce - for example the rhythm and pressure of non-nutritive and nutritive sucking, and how they change over the first weeks - so that this table grows to match what the oral cavity can actually do. | The same instrumentation, against each new finding's paradigm and measures. |

**Engineering Deliverables**: what the Artie Framework and Artie00 will be capable of after this project is complete.

| Deliverable | Explanation | Verification method |
|---|---|---|
| **Artie Framework release** | This is the first project to exercise Artie Framework, so it requires the first Artie Framework release: a known-good combination of every component, pinned to a GitHub release and git tag. | A release manifest generated from components whose CI (including the nightly whole-workspace run) is green; the oral cavity built, deployed and tested using only the released versions; and the getting-started steps followed on a clean machine. |
| **A biomimetic oral cavity** | A newborn-scale oral cavity and soft tongue, reproducing BabyBot's, and capable of being extended to include lips (P2) and a vocal tract (P3). | Reproduces BabyBot's published behaviours, on the measures BabyBot reports. Dimensions within the newborn anatomy ranges from the literature review. The extension points for lips and vocal tract reviewed against P2's and P3's needs before the design is frozen. |
| **A mechanism to manufacture soft robotics components** | A cost-efficient, reliable process for making soft robotics components in low volumes, with commodity tools. | A documented process that someone other than its author follows to make a working tongue. Cost and build time per part recorded, and the fraction of parts that pass inspection. Reliability measured by cycling parts to failure, and reported as cycles to failure. |
| **A control mechanism for a soft robotic tongue** | Firmware, a driver, an interface, its API client and a CLI module, through which any controller can drive the tongue and read its sensors - and which could be expanded upon to include control of other soft robotics components. | Unit, integration and hardware tests run through Artie Tool. The control and sensing rates keep up with the sucking rhythm. Teleoperated from Workbench. Each research controller runs on it without changes to it. |

**Research Deliverables**: what this project contributes to research, and how it reaches publication.

The publication is a white paper-style publication in a conference, showing a sort of "Hey look, we made a robotics framework,
here's how it works, and we also did something kind of interesting with it". Each deliverable below advances one of its topics.

| Deliverable | Explanation | Publication |
|---|---|---|
| **An analysis of control schemes for motor development** | Each theory of motor development suggests a different way for the tongue to learn to suck, and so a different controller to build and compare (to be checked against the papers before anything is designed around them):<br>- [T-M2: Dynamic Systems Theory](../theories.md#t-m2-dynamic-systems-theory): no central motor program; a coordinated suck emerges from the interaction of the tongue's mechanics, the task, and the environment (such as fluid flow). A controller in this style is a set of coupled dynamics - dynamic field theory gives one way to build it.<br>- [T-M3: Neuronal Group Selection Theory](../theories.md#t-m3-neuronal-group-selection-theory): a varied repertoire of movements at first, from which the ones that work are selected using sensory feedback, leading to adaptable variation. A controller in this style starts from wide variability and narrows it by selection.<br>- [T-M4: Reinforcement from Sensorimotor Predictability](../theories.md#t-m4-reinforcement-from-sensorimotor-predictability): movements are reinforced as their sensory consequences become predictable. A controller in this style is rewarded by its own prediction accuracy.<br>The comparison: which controllers reproduce F-M2's developmental course (including its early immaturity), and how closely. | Understanding of the biological plausibility of various motor development theories: the "something kind of interesting" half of the paper. |
| **Artie Framework, as a developmental robotics framework** | The framework's first real use, end to end: a new subsystem designed, built, deployed and experimented on through it, with the bugs and rough edges that turned up fixed along the way. | Developmental Robotics framework: the "here's how it works" half of the paper, with this project as the worked example. |
| **A low-volume soft robotics manufacturing process** | The manufacturing process from the engineering deliverables, documented well enough for another lab to follow. | Soft robotics manufacturing/low-volume development processes. |
| **Soft robotics reliability data** | How the soft parts wear and fail over many cycles, from the reliability testing in the engineering deliverables. | Understanding of soft robotics component reliability. |


## Literature that feeds into this project

- [R1: Soft robotic tongue](../robotics.md#r1-soft-robotic-tongue).
- [R2: BabyBot](../robotics.md#r2-babybot) - the oral cavity and feeding behaviours to reproduce.
- [R6: A soft robotic tongue](../robotics.md#r6-a-soft-robotic-tongue-mechatronic-design-and-surface-reconstruction) - a separate,
  pneumatically actuated soft tongue made from 3D-printed molds: a candidate for how to actuate and manufacture ours.
- Physiology overviews in [Robotics references](../robotics.md#physiology-overviews): *Suckling, Feeding, and Swallowing*, and the biomechanics of the temporomandibular joint.
- [F-M2](../../requirements/research/motor.md#f-m2-breathing-sucking-and-swallowing) (Vice and Gewolb), and the term-neonate
  study its notes mention (Bamford et al., *The Relationship between rhythmic swallowing and breathing during suckle feeding in
  term neonates*): the infant data the robot is compared against.
- The theories of motor development the research deliverables compare: [T-M2 - DST](../theories.md#t-m2-dynamic-systems-theory),
  [T-M3 - NGST](../theories.md#t-m3-neuronal-group-selection-theory), [T-M4 RSP](../theories.md#t-m4-reinforcement-from-sensorimotor-predictability),
  and the dynamic field theory papers listed with T-M2.
- [Soft Robot Toolkit](../robotics.md#soft-robots), for low-volume soft robotics manufacturing.
- TODO: background literature review. Still to find and read:
    - Gewolb and Vice (2006) and Gewolb et al. (2001), the quantitative companion to F-M2's paper and its recording and
      detection methods. The plausibility protocol's statistics and detection criteria depend on them (see
      [P1-BP1's references](#references-for-this-protocol)).
    - Newborn oral anatomy and dimensions (tongue, palate, jaw), to size the oral cavity.
    - How infant sucking is measured (intraoral suction and expression pressure, suck-swallow-breathe rhythm), so the robot can be
      measured the same way.
    - The newborn oral reflexes (rooting, sucking) and how feeding develops over the first weeks, for new findings.
    - Soft actuator fabrication and fatigue (molding and casting, silicone choice, failure modes), for the manufacturing and
      reliability deliverables.

## Changes to engineering requirements

These requirements files will need the following changes as a result of this project:

Artie00's current "mouth" is an LCD and LED behind the mouth MCU and driver. The oral cavity is a new, physical subsystem,
and it replaces the LCD mouth (open question 5).

- [Mechanical](https://github.com/ArtieBots/Artie00/blob/main/docs/requirements/mechanical-design-requirements.md)
    - An oral cavity (tongue, palate, jaw) at full-term newborn scale, from the newborn anatomy in the literature review.
    - A tongue capable of the movements the reproduced sucking needs (TODO: from BabyBot's design and the infant literature).
    - Soft components that can be made in low volume with commodity tools (for example 3D-printed molds and cast silicone),
      in keeping with the existing "ease of procurement" and "ease of construction" items.
    - A tongue and soft parts that can be replaced without disassembling the head, since soft parts wear out.
    - If the scope includes nutritive sucking: liquid handling - a supply, a path for swallowed liquid, sealing, and cleaning.
    - Room in the head for the oral cavity's actuators, sensors and electronics, and for P2's lips and face later.
- [Electrical](https://github.com/ArtieBots/Artie00/blob/main/docs/requirements/electronic-design-requirements.md)
    - Actuation for the tongue (and jaw), with whatever drive electronics it needs (TODO: pneumatic, cable-driven or motor,
      following BabyBot's design).
    - Sensing to measure what the infant studies measure: intraoral pressure at least, and timing of sucks and swallows.
    - An MCU for the oral cavity on the CAN bus, or the mouth MCU extended to do it.
    - The oral cavity's power budget, and power supply changes if needed.
- [Firmware](../../requirements/firmware-requirements.md)
    - Firmware for the oral cavity MCU: actuator control and sensor sampling at a rate fast enough for the sucking rhythm,
      logging over CAN as in the [logging specification](https://github.com/ArtieBots/ArDK/blob/main/docs/specifications/Logging.md).
- [Drivers](../../requirements/driver-requirements.md)
    - A driver for the oral cavity that exposes actuation and sensor data on the microservices plane, so controllers run as
      ordinary Artie services.
- [Libraries](https://github.com/ArtieBots/ArDK/blob/main/docs/requirements/library-requirements.md)
    - An interface definition for the oral cavity (or a more general soft-actuator interface), with its API client, as ArDK's
      library guide requires for any new interface.
- [Artie CLI](https://github.com/ArtieBots/ArtieCLI/blob/main/docs/requirements/artie-cli-requirements.md)
    - A CLI module for the oral cavity interface, for testing the driver and hardware. Every new interface gets one.
- [Artie Tool](https://github.com/ArtieBots/ArtieTool/blob/main/docs/requirements/artie-tool-requirements.md)
    - Build, flash and test tasks for the new firmware and driver. The existing requirements already cover these kinds of task.
    - The experiment tasks (TE1 to TE3) are needed for the research phase: running the controllers through the comparison
      experiments and exporting the results.
- [ArtieExperiments](https://github.com/ArtieBots/ArtieExperiments)
    - The first experiments, for F-M2 (from Vice and Gewolb, and the term data of Bamford et al.), the first benchmark,
      and P1-BP1's machine-readable half, following its
      [specification](https://github.com/ArtieBots/ArtieExperiments/blob/main/docs/specifications/Experiments.md).
- [Artie Workbench](https://github.com/ArtieBots/ArtieWorkbench/blob/main/docs/requirements/artie-workbench-requirements.md)
    - Viewing the oral cavity's sensor data live and after the fact (W12), and teleoperating it (W9) while developing it.

## Implementation plan

A first outline, in roughly the order it can happen. Phases 2 and 3 can overlap, and the Artie Framework release can happen
alongside phases 2 to 4.

1. **Review.** The literature review above; a close read of BabyBot's design, and of R6's pneumatic tongue; BabyBot's license. Settle the
   open questions, and turn the requirement changes above into actual requirements in each file.
2. **Mechanical prototype.** Reproduce BabyBot's tongue and oral cavity on the bench, then adapt it for Artie00:
   manufacturability, cost, reliability, newborn scale, replaceable soft parts. Develop the low-volume manufacturing process
   alongside, and start measuring how the soft parts wear.
3. **Electronics, firmware and driver.** Actuation and sensing electronics, the oral cavity MCU's firmware, its driver,
   interface, API client and CLI module, built and tested through Artie Tool.
4. **Integration and validation.** Fit the oral cavity into Artie00's head, and reproduce BabyBot's published results with it.
   This is the engineering milestone: a working, documented oral cavity, and the first Artie Framework release.
5. **Research.** Build the controllers the theories suggest (see the research deliverables), run them through experiments
   designed after the infant studies, and compare them against F-M2's developmental data.
6. **Write-up.** The publication.


## Projects this one unlocks

See the [roadmap](./README.md#roadmap).

| Project | Why it needs P1 |
|---|---|
| P2: Facial muscles | Reuses P1's soft robotics manufacturing process and its control mechanism, extended to more muscles. The lips close the oral cavity P1 builds, which is what makes sucking-based paradigms (such as the preferential sucking paradigm) possible. |
| P3: Vocal tract | The oral cavity and tongue are the vocal tract's articulators, so P3 extends P1's hardware rather than starting over, and builds on its motor control findings. |
| P4: Neck and shoulders | Takes the motor control approach P1 settles on (and its framework support: driver, interface, experiments) to larger muscle groups. The head's final layout - P1's oral cavity and P2's face - sets what the neck has to carry. |

## Open questions

1. Scope: sucking alone, or sucking, swallowing and breathing together (as in F-M2)?
2. Which parts of BabyBot's design to reproduce as-is, and which to adapt for Artie00.
3. The license on BabyBot's design, and on anything we reuse from it. So far (see [R2's notes](../robotics.md#r2-babybot)):
   the paper is CC BY 4.0, no patent turned up, and no design files are published, so rebuilding it from the paper looks
   free to do; files would have to be asked for.
4. What counts as success: matching BabyBot's results, or matching F-M2's infant data directly?
5. ~~Does the oral cavity replace Artie00's LCD mouth, or sit behind it until P2 adds a face?~~ Decided: it replaces the
   LCD mouth. The LCD dates from a less ambitious plan.
6. Non-nutritive sucking only (dry), or nutritive sucking with liquid? Liquid makes the findings more faithful, and the
   mechanics, sealing and cleaning much harder.
7. How the tongue is actuated, which decides most of the electrical requirements. Follow BabyBot, or choose something easier
   to manufacture and control (see [R6](../robotics.md#r6-a-soft-robotic-tongue-mechatronic-design-and-surface-reconstruction)
   for a pneumatic soft tongue, and [R4](../robotics.md#r4-musculoskeletal-robots) and [R5](../robotics.md#r5-series-elastic-cable-actuator-based-on-the-hill-muscle-model)
   for muscle-like actuators)?
8. Can the [plausibility protocol](#p1-bp1-plausibility-protocol-for-f-m2) run all its individuals on the robot? Each
   individual is a complete developmental run, and soft parts wear. If not, which individuals run in simulation, and how is
   the simulation checked against the robot?

## Appendix 1: Verification methodologies

TODO: the verification methods for the engineering deliverables, in full detail.

### P1-BP1: Plausibility protocol for F-M2

**Status: Draft, not yet committed to.** This is the
[plausibility protocol](../biological-plausibility.md#the-protocol) for the research deliverable
*an analysis of control schemes for motor development*. It is committed to (frozen, and changed only
by recorded amendments) before any test experiment is run on a controller. Values marked
*TODO* need the full text of the source papers, which have not been read yet. Only their abstracts
have. The protocol assumes open questions 1 and 6 are answered "sucking, swallowing and breathing
together" and "nutritive". With dry sucking alone, F-M2 cannot be tested, and this protocol would
shrink to the suck-rhythm findings the literature review adds.

#### System, boundary, and substrate

- **System under study:** how a newborn's oral motor control coordinates sucking, swallowing, and
  breathing during bottle feeding, and how that coordination matures with practice.
- **Inside the boundary** (what the controllers are responsible for): the timing and force of
  tongue and jaw movements, when to swallow, and how breathing is fitted around sucking and
  swallowing.
- **Outside the boundary** (held as close to the infant studies as practical, and listed as
  differences where they aren't): the bottle and nipple, the fluid and its flow rate, the
  respiratory mechanics themselves (the robot's airway is a pump driven at the rate the controller
  asks for), and the swallow mechanics after the swallow is triggered.
- **Substrate:** the Artie00 oral cavity (*in robo*). Whether some individuals can be run in
  simulation is open question 8, below. If they are, they are reported separately.

#### Benchmark (v0)

| Experiment | Source | Primary outcomes | Role |
|---|---|---|---|
| **E1** - earliest feeding | [F-M2](../../requirements/research/motor.md#f-m2-breathing-sucking-and-swallowing): Vice and Gewolb, 32-33.9 weeks postmenstrual age (PMA) | O1, O2, O3 | Calibration |
| **E2** - mature term feeding | Bamford et al. (1992), term neonates | O2, O3 | Calibration |
| **E3** - maturation | F-M2: Vice and Gewolb, 34-35.9 and ≥36 weeks PMA | O1, O2, O3, as a trajectory across the bands | Test |
| **E4** - fluid (candidate) | Mizuno et al. (2002): breast milk, formula and water in term neonates | O3 under each fluid, and breathing rate | Test, if added as a finding |

The split puts the two ends of development in calibration, and the course between them in test.
A controller may be tuned so that it starts immature (E1) and ends mature (E2), and the time
mapping may be fitted to those two points. It must then produce the course in between (E3), and the
way coordination responds to a change of fluid it was never trained on (E4), without further tuning.
E1 and E3 come from the same infants, so E3 tests generalisation across development, not across
studies. E4 is the independent test, and adding it as a finding is part of the literature review.

**The infants behind E1 and E3** (from Vice and Gewolb's full text): 34 preterm infants (18 boys)
born at 26-33 weeks' gestation (mean 28.4) weighing 718-1590 g (mean 1065 g), each studied weekly on
two or more occasions from 1-5 days after oral feeding began (usually at 32-34 weeks PMA) until
discharge, between 32.1 and 39.6 weeks PMA. Every feed was a normally scheduled bottle feed of the
infant's usual breast milk or preterm formula - nutritive sucking, which is why the protocol assumes
"nutritive" for open question 6.

#### Primary outcomes

From Vice and Gewolb's full text, which describes these patterns qualitatively:

- **O1:** a few infants at 32-33 weeks PMA showed short runs (5-7 s) of *apneic swallows* - several
  swallows with no breaths between them - alternating with runs of tidal breathing, most often with a
  period of 10-16 s. The pattern never lasted a whole feed, and was seen only in the earliest studies.
- **O2:** swallow and breathing rhythms "clash" (swallowing at about 60/min against breathing at, for
  example, 48/min), and the breathing phase drifts relative to swallows ("modulation") until it settles
  into *islands of stability* lasting 2-5 s. Islands became more common with age.
- **O3:** the commonest relationships are expiration-swallow-expiration and
  inspiration-swallow-expiration, though every phase relationship occurs; expiration follows the
  swallow in most cases, especially at term. Stable 2:1 swallow:breath ratios appear occasionally in
  older preterm infants.

The paper gives no numbers for O1-O3: no counts of infants or feeds showing O1, and no means or
standard deviations for O2 or O3. Those come from the same group's quantitative companion,
Gewolb and Vice (2006), which this protocol should take its O1-O3 statistics from (*TODO*: get and
read it).

| ID | Outcome | Level | Measured from | Developmental claim it tests |
|---|---|---|---|---|
| **O1** | Proportion of feeds showing *alternating blocks* of suck-swallow and breathing | B | Swallow and breath event timing | Seen only in the earliest studies (32-33 weeks PMA), then disappears |
| **O2** | Stability of the phase of swallows within the breathing cycle (for example, the circular variance of swallow phase within each feed) | P | Pharyngeal pressure and airflow | Stabilises with age |
| **O3** | The distribution of swallow:breath ratios, and of where in the breathing cycle swallows fall (for example, the proportion of swallows followed by inspiration) | P | Pharyngeal pressure and airflow | Matures with age; depends on the fluid (E4) |

Vice and Gewolb also report narial–thoracic synchronisation (the proportion of breaths in which
nasal airflow and chest movement coincide), which rises with age. That is a property of
respiratory mechanics, which is outside the boundary. It is listed in the profile as *not runnable*,
not as a failure.

**Measurement mapping.** Pharyngeal pressure → the robot's pharyngeal pressure sensor; nasal
airflow → airflow at the robot's airway; thoraco-abdominal movement → the airway pump's
displacement. Swallows and breaths are detected from the robot's signals with the papers'
criteria. The infant recordings used a transnasal pharyngeal pressure catheter, a nasal thermistor and a
thoracic strain gauge; the criteria for detecting swallows and breaths from them are in Gewolb et al.
(2001), which Vice and Gewolb's methods cite rather than restate (*TODO*: get and read it). No mapping
parameter is fitted to the infant data.

#### Margins

*TODO*, once the statistics are extracted from Gewolb and Vice (2006) and Bamford et al. (1992):
Vice and Gewolb (2008) reports O1-O3 only qualitatively, so it cannot supply margins on its own. Δ for
each outcome comes from the
[usual order](../biological-plausibility.md#choosing-the-margin-δ). Between-study variation is
possible for O2 and O3 at term, since Bamford et al., Mizuno et al. and Qureshi et al. (1999) all
measure term swallow–breath coordination. Otherwise Δ is the small-telescopes margin, from Vice and
Gewolb's 34 infants. O1 is a proportion, and its margin is on the difference in proportions.

#### Individuals and sample size

- **Individual:** one complete developmental run of one controller, from its declared immature
  initial state through to the end of E3, with its own seed and its own draw of the parameters that
  stand for individual differences. The learned state is reset between individuals. Repeated
  feeds within a run are repeated measures of that individual, analysed the way Vice and Gewolb
  analyse weekly recordings of the same infant.
- **Hardware:** every run records the tongue part used, and each part's cycle count, so that
  wear and part-to-part differences can be checked as covariates.
- **How many:** an equivalence power analysis for each primary outcome, from the infants'
  standard deviations and Δ, aiming at 80% power (*TODO*: needs the standard deviations from Gewolb and
  Vice, 2006). With only a few robot individuals, the
  [single-case fallback](../biological-plausibility.md#when-there-are-only-a-few-robot-individuals)
  supports "within the infant range" and nothing more.
- **Fixed sample.** The number of individuals is set here. Results are not looked at until every
  individual has run, so the decision to stop can't depend on how the results look.

#### Time mapping

Robot development is indexed by cumulative feeding experience (feeds completed). It is mapped to
PMA by a monotonic function with two parameters, fitted so that the robot's start matches E1's age
band and its end matches term (E2). Those two parameters are free parameters, fitted on calibration
experiments only. E3's age bands are then read off the mapping.

#### Constraint ledger

| Constraint | Kind | Source |
|---|---|---|
| The controller uses only signals an infant can sense: oral touch and pressure, fluid in the mouth and pharynx, its own movements, and respiratory sensation. It has no access to the experiment's measurements or to a "coordination score". | Hard | Boundary statement |
| The learning signal is one an infant could have: for example, fluid intake, satiation, and sensory consequences such as coughing or choking. Not an error computed by the experimenter. | Hard | Boundary statement |
| The total feeding experience a controller gets to reach maturity is no more than infants get over the same span of PMA (feeds per day × days). | Hard | *TODO*: feeding frequency from the literature review |
| Sensorimotor delays are no shorter than the infant's. | Hard | *TODO*: from the literature review |
| Brainstem pattern generators for sucking, swallowing and breathing exist. A controller with nothing playing that role is reported as a soft violation. This bears on T-M2, which denies a central motor program, so it is discussed before the protocol is frozen. | Soft | Robotics references, physiology overview 2 (*Suckling, Feeding, and Swallowing*): *TODO*, check |

#### Mechanisms compared

| Mechanism | Theory | Free choices and free parameters |
|---|---|---|
| **DST controller** | [T-M2](../theories.md#t-m2-dynamic-systems-theory) | *TODO*, when designed (for example, the dynamic field's parameters and its coupling to the tongue's mechanics) |
| **NGST controller** | [T-M3](../theories.md#t-m3-neuronal-group-selection-theory) | *TODO* (for example, the initial repertoire, its variability, and the selection rule) |
| **RSP controller** | [T-M4](../theories.md#t-m4-reinforcement-from-sensorimotor-predictability) | *TODO* (for example, the predictor, and how prediction accuracy becomes reward) |
| **Null: no development** | - | The controller frozen at its E1 state. It sets the floor for E3. |
| **Null: fixed mature** | - | A hand-tuned mature pattern from the start, with no immaturity. It shows what fitting E2 without development looks like. |

Each controller's free parameters get a declared range, and robustness (the fraction of that range
for which Claims 1 and 2 still hold on E1 and E2) is reported. The **ceiling** for E3 is the
sampling distribution of Vice and Gewolb's own statistics (an optimistic ceiling, since there is no
replication of their preterm data). For E4 it is the same for Mizuno et al.'s.

#### Analysis

- **Claims 1 and 2,** per controller, for each primary outcome and age band of E3 (and each fluid of
  E4), with Welch TOST at α = 0.05. O1, O2 and O3 at each band are trajectory points, so they are also
  fitted with a mixed-effects model across bands, as the infants' data is, and its parameters get
  equivalence tests.
- **"Equivalent across development"** means equivalent on every primary outcome at every E3 band.
  It is an intersection–union claim, so it needs no multiplicity correction. Reports of which
  outcomes passed use Holm's correction.
- **Claim 4:** Δelpd and SE between each pair of controllers on E3 and E4. With so few test
  experiments, the comparison is reported but treated as weak unless the difference is large. The
  per-experiment normalised score *s<sub>e</sub>* is reported for each controller.

#### Exclusions and amendments

- A run interrupted by a hardware failure (a torn tongue, a crashed driver) resumes from its saved
  learned state on a replacement part, and the replacement is recorded. A run that loses more than
  *TODO* feeds to failures is excluded and re-run from scratch. Every exclusion is reported.
- Feeds are excluded only by the infant papers' own exclusion rules. Vice and Gewolb state none for
  feeds, only eligibility criteria for infants: older than 32 weeks PMA when studied and 24 weeks
  gestational age at birth, bottle-fed for about half their oral feeds, and no intraventricular
  hemorrhage above grade 2, concurrent sepsis, craniofacial anomalies or maternal drug abuse. These have
  no robot equivalent beyond "a healthy, working individual". (*TODO*: check Gewolb and Vice (2006) and
  Bamford et al. (1992) for feed-level exclusion rules.)
- Any change to this protocol after the first test experiment is run is committed as an amendment,
  with the reason, and reported with the results.

#### References for this protocol

- Bamford, O., Taciak, V., & Gewolb, I. H. (1992). The relationship between rhythmic swallowing and breathing during suckle feeding in term neonates. *Pediatric Research*. DOI [10.1203/00006450-199206000-00016](https://doi.org/10.1203/00006450-199206000-00016) (`bamford-swallowing`)
- Gewolb, I. H., Vice, F. L., Schweitzer-Kenney, E. L., Taciak, V. L., & Bosma, J. F. (2001). Developmental patterns of rhythmic suck and swallow in preterm infants. *Developmental Medicine & Child Neurology*, 43, 22-27. DOI [10.1111/j.1469-8749.2001.tb00381.x](https://doi.org/10.1111/j.1469-8749.2001.tb00381.x) - the recording and detection methods Vice and Gewolb cite. Not yet read.
- Gewolb, I. H., & Vice, F. L. (2006). Maturational changes in the rhythms, patterning, and coordination of respiration and swallow during feeding in preterm and term infants. *Developmental Medicine & Child Neurology*, 48, 589-594. DOI [10.1017/S001216220600123X](https://doi.org/10.1017/S001216220600123X) - the quantitative source for O1-O3. Not yet read.
- Mizuno, K., Ueda, A., & Takeuchi, T. (2002). Effects of different fluids on the relationship between swallowing and breathing during nutritive sucking in neonates. *Biology of the Neonate*. DOI [10.1159/000047183](https://doi.org/10.1159/000047183) (`mizuno-fluids`)
- Qureshi, M., et al. (1999). Changes in rhythmic swallow patterns and swallow-breath interactions during suckle feeding in term infants during the first month of life. *Pediatric Research* (abstract). DOI [10.1203/00006450-199904020-01304](https://doi.org/10.1203/00006450-199904020-01304) (`qureshi-swallow`)
- Vice, F. L., & Gewolb, I. H. (2008). Respiratory patterns and strategies during feeding in preterm infants. *Developmental Medicine & Child Neurology*. DOI [10.1111/j.1469-8749.2008.02065.x](https://doi.org/10.1111/j.1469-8749.2008.02065.x) (`vice-respiratory`)

## Appendix 2: Implementation details

TODO: this section serves as a scratch space for proposing implementation details and narrowing them down until we are left with a solid plan for accomplishing the project.
