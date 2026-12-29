# P1: Oral Cavity

[Projects](./README.md) | [Research plan](../README.md)

## Summary

This is the first Artie research project. It seeks to:

* Implement an oral cavity for Artie00, starting from the BabyBot paper [R2](../robotics.md#r2-babybot), improving upon the design's manufacturability, cost, reliability, etc. as necessary for Artie's purposes.
* Serve as the first project to make use of the Artie Framework, and thereby exercise the code, finding and fixing bugs and rough edges along the way.
* Make use of the robotic tongue to explore theories of motor development, with an attempt to provide supporting evidence for one.

## Status

**Under Review**: This project is under discussion.

## Outputs

**TODO**: Choose which of the candidate findings below this project takes on (open question 9).

**Findings Deliverables**: what Artie00 will be able to do that matches what a human can do, once this project is complete.

| Finding | Explanation | Verification method |
|---|---|---|
| [F-M2](../../requirements/research/motor.md#f-m2-breathing-sucking-and-swallowing): breathe, suck, and swallow in combination | Artie00 coordinates sucking and swallowing (and, depending on scope - see open question 1 - breathing) the way a newborn does, and improves that coordination with practice, as preterm infants do. | [P1-BP1](#p1-bp1-plausibility-protocol-for-f-m2): instrumented feeding trials, run through the experiments of the newborn-feeding benchmark, recording the measures the infant studies report (swallow and breath timing, pharyngeal pressure and airflow). F-M2 is met when at least one controller is [admissible](../research-outcomes.md#claim-0-admissible) and [reproduces](../research-outcomes.md#claim-1-reproduces) it, and the target is that it is [equivalent](../research-outcomes.md#claim-2-equivalent) to the infants at every age band, which shows the coordination maturing rather than only its end state. |
| Candidate, for sucking alone (no liquid): [F-M24](../../requirements/research/motor.md#f-m24-non-nutritive-sucking-at-birth) | Non-nutritive sucking: bursts and pauses, at term and preterm. | The same instrumentation, against the finding's paradigm and measures. |
| Candidates, for sucking and swallowing: [F-M15](../../requirements/research/motor.md#f-m15-suck-and-swallow-rhythm-in-the-first-month), [F-M16](../../requirements/research/motor.md#f-m16-preterm-suck-rhythm-matures-with-age), [F-M18](../../requirements/research/motor.md#f-m18-milk-transfer-in-preterm-infants), [F-M23](../../requirements/research/motor.md#f-m23-vacuum-and-tongue-movement-in-breastfeeding), [F-M27](../../requirements/research/motor.md#f-m27-sucking-develops-in-stages), [F-M28](../../requirements/research/motor.md#f-m28-preterm-feeding-efficiency-and-experience), [F-M29](../../requirements/research/motor.md#f-m29-feeding-experience-predicts-preterm-feeding), [F-M31](../../requirements/research/motor.md#f-m31-sucking-bursts-lengthen-over-six-months), [F-M32](../../requirements/research/motor.md#f-m32-newborns-control-the-shape-of-a-suck), [F-M33](../../requirements/research/motor.md#f-m33-preterm-infants-suck-more-weakly-than-term-infants) | The rhythm of sucking and swallowing, how it changes over the first weeks (and with experience), the pressure of a suck, the milk it moves, and how the tongue and suction do it. | As above, plus liquid. |
| Candidates, for sucking, swallowing and breathing: [F-M17](../../requirements/research/motor.md#f-m17-swallowing-moves-to-the-end-of-inspiration), [F-M19](../../requirements/research/motor.md#f-m19-breathing-is-reduced-during-bottle-feeding), [F-M20](../../requirements/research/motor.md#f-m20-swallowing-and-breathing-over-the-first-year), [F-M21](../../requirements/research/motor.md#f-m21-breastfeeding-compared-with-bottle-feeding), [F-M22](../../requirements/research/motor.md#f-m22-nutritive-and-non-nutritive-sucking), [F-M25](../../requirements/research/motor.md#f-m25-faster-milk-flow-changes-sucking-and-breathing), [F-M26](../../requirements/research/motor.md#f-m26-milk-flow-in-preterm-infants), [F-M30](../../requirements/research/motor.md#f-m30-swallowing-pauses-shorten-with-gestation) | Where swallows fall in the breathing cycle, what feeding does to breathing, and how the bottle (or breast) and the flow of milk change both. | As above, plus a controllable airway. |

**Engineering Deliverables**: what the Artie Framework and Artie00 will be capable of after this project is complete.

| Deliverable | Explanation | Verification method |
|---|---|---|
| **Artie Framework release** | This is the first project to exercise Artie Framework, so it requires the first Artie Framework release: a known-good combination of every component, pinned to a GitHub release and git tag. | A release manifest generated from components whose CI (including the nightly whole-workspace run) is green; the oral cavity built, deployed and tested using only the released versions; and the getting-started steps followed on a clean machine. |
| **A biomimetic oral cavity** | A newborn-scale oral cavity and soft tongue, reproducing BabyBot's, and capable of being extended to include lips (P2) and a vocal tract (P3). | Reproduces BabyBot's published behaviors, on the measures BabyBot reports. Dimensions within the newborn anatomy ranges from the literature review. The extension points for lips and vocal tract reviewed against P2's and P3's needs before the design is frozen. |
| **A mechanism to manufacture soft robotics components** | A cost-efficient, reliable process for making soft robotics components in low volumes, with commodity tools. | A documented process that someone other than its author follows to make a working tongue. Cost and build time per part recorded, and the fraction of parts that pass inspection. Reliability measured by cycling parts to failure, and reported as cycles to failure. |
| **A control mechanism for a soft robotic tongue** | Firmware, a driver, an interface, its API client and a CLI module, through which any controller can drive the tongue and read its sensors - and which could be expanded upon to include control of other soft robotics components. | Unit, integration and hardware tests run through Artie Tool. The control and sensing rates keep up with the sucking rhythm. Teleoperated from Workbench. Each research controller runs on it without changes to it. |

**Research Deliverables**: what this project contributes to research, and how it reaches publication.

| Deliverable | Explanation | Publication |
|---|---|---|
| **An analysis of control schemes for motor development** | Each theory of motor development suggests a different way for the tongue to learn to suck, and so a different controller (a *mechanism*) to build and compare (to be checked against the papers before anything is designed around them):<br>- [T-M2: Dynamic Systems Theory](../theories.md#t-m2-dynamic-systems-theory): no central motor program; a coordinated suck emerges from the interaction of the tongue's mechanics, the task, and the environment (such as fluid flow). A controller in this style is a set of coupled dynamics - dynamic field theory gives one way to build it.<br>- [T-M3: Neuronal Group Selection Theory](../theories.md#t-m3-neuronal-group-selection-theory): a varied repertoire of movements at first, from which the ones that work are selected using sensory feedback, leading to adaptable variation. A controller in this style starts from wide variability and narrows it by selection.<br>- [T-M4: Reinforcement from Sensorimotor Predictability](../theories.md#t-m4-reinforcement-from-sensorimotor-predictability): movements are reinforced as their sensory consequences become predictable. A controller in this style is rewarded by its own prediction accuracy.<br>The comparison runs under [P1-BP1](#p1-bp1-plausibility-protocol-for-f-m2): Claims 0-3 for each controller on F-M2's developmental course (including its early immaturity), then Claim 4 between the admissible ones. | Academic publication providing support for a particular theory of motor development. |
| **Artie Framework, as a developmental robotics framework** | The framework's first real use, end to end: a new subsystem designed, built, deployed and experimented on through it, with the bugs and rough edges that turned up fixed along the way. | GitHub release: a tagged release of the Developmental Robotics Framework |
| **A low-volume soft robotics manufacturing process** | The manufacturing process from the engineering deliverables, documented well enough for another lab to follow. | Academic publication if possible, otherwise dcumentation for other Artie researchers to follow. Soft robotics manufacturing/low-volume development processes. |
| **Soft robotics reliability data** | How the soft parts wear and fail over many cycles, from the reliability testing in the engineering deliverables. | Part of the publication above. Understanding of soft robotics component reliability. |

**Target research outcomes**: in the terms of [Research Outcomes](../research-outcomes.md), P1 aims for all three kinds of result.

1. **Engineering results**: the oral cavity, its manufacturing process, the reliability data, and the Artie
   Framework itself (the last three research deliverables above).
2. **A finding result** for F-M2, from the control schemes analysis. The target is equivalence across development,
   and ideally generalization to the held-out experiments. Worded as Research Outcomes prescribes, with the numbers
   still to be filled in:

   > Under protocol P1-BP1 (newborn-feeding v1), the *\<name\>* controller (implementing theory *T-M…*) is
   > admissible, and is statistically equivalent to preterm infants on O1-O3 of F-M2 at every age band of
   > E-M2-3, within margins *Δ* (two one-sided tests, α = 0.05, *n* robot individuals, 34 infants), at the
   > behavioral and physiological levels, on the held-out test experiments E-M2-3 and E-M?-1. Its *k* free
   > parameters were tuned on E-M2-1 and E-M2-2 only.

   The fallbacks, in order: equivalence on some outcomes or bands (with Holm's correction), reproduction without
   equivalence, and, with too few robot individuals, "within the infant range". Each is still a result, and is
   reported as such.
3. **An increase in biological plausibility**: Claim 4 between the admissible controllers. No mechanism for F-M2
   exists yet, so P1's controllers are compared with each other and with the nulls. With only two test experiments
   the comparison is weak unless the difference is large, and it is reported as such.

### Publication venues

**Target: [IEEE ICDL](https://attend.ieee.org/icdl-2026/) 2028**, entered for the BabyBot Challenge. ICDL 2028 has
not been announced yet, so its dates below are estimated from ICDL 2026. (Researched by AI on 2026-12-14; confirm
against each venue's call for papers.)

ICDL 2026, for reference ([call for papers](https://attend.ieee.org/icdl-2026/contribute/call-for-papers)):

* Held 15-18 September 2026 in Kyoto. ICDL 2027 is in Campinas, Brazil, 21-24 September 2027.
* Full papers were due 13 March 2026, extended to 3 April. Late-breaking results were due 12 June.
* Full papers are 6 pages including references, in IEEE format, and are published in IEEE Xplore. Late-breaking
  results are 1-2 page posters, not in Xplore. Published journal articles can also be presented as posters.
* Its topics include motor development and embodied learning in biological systems and robots.
* Its [BabyBot Challenge](https://attend.ieee.org/icdl-2026/program/awards-competition) is an award for computational
  models that account for specific findings from developmental research. (It shares a name with
  [R2](../robotics.md#r2-babybot) but is unrelated to it.)
* It has no registered-report track, so step 7 of the implementation plan becomes a public preregistration of the
  frozen protocol (for example on OSF).

| Venue | Deadline | What it suits | Fit with the schedule |
|---|---|---|---|
| **ICDL 2028** (target) | About March 2028 (estimated) | The full P1 paper: the controllers against the infant findings, entered for the BabyBot Challenge | The placeholder schedule finishes in mid-January 2028, about two months early |
| CogSci 2028 | About early February 2028 (estimated; CogSci 2026's was [2 February](https://cognitivesciencesociety.org/?p=216392)) | The same paper, for developmental psychologists | Tight: about two weeks of buffer |
| RoboSoft 2028 | 15 October 2027 ([IEEE-RAS](https://www.ieee-ras.org/events/category/important-dates/)) | A separate hardware paper: the tongue's design, manufacturing and reliability | Needs the build and reliability tests done by early October 2027 |
| ICDL 2027 (Campinas) | About June 2027 for late-breaking results (estimated) | A 1-2 page poster on the platform and the planned study, for early feedback | Feasible; full results are not |
| IEEE TCDS (journal) | Rolling | A longer version of the full paper | No deadline; ICDL lets published journal articles be presented as posters |


## Background Literature (in reading order)

### Read this first

1. Tamilia et al. (2014), *Technological Solutions and Main Indices for the Assessment of Newborns' Nutritive Sucking: A Review*. DOI [10.3390/s140100634](https://doi.org/10.3390/s140100634) (`tamilia-sucking`). An overview of how newborn suck, swallow and breathe experiments are done, and what they measure. Open access.

### Theoretical background

The theories of motor development that the research deliverables compare, and what drives newborn feeding.

**General:**

2. Hadders-Algra (2018), *Early human motor development: From variation to the ability to vary and adapt*. DOI [10.1016/j.neubiorev.2018.05.009](https://doi.org/10.1016/j.neubiorev.2018.05.009) (`haddersalgra-early`). Background for the movement findings and the theories.
3. Barlow (2009), *Central pattern generation involved in oral and respiratory control for feeding in the term infant*. DOI [10.1097/MOO.0b013e32832b312a](https://doi.org/10.1097/MOO.0b013e32832b312a) (`barlow-cpg`). Background for building mechanisms that reproduce the feeding findings. Free to read on PubMed Central.
4. *Suckling, Feeding, and Swallowing: Behaviors, Circuits, and Targets for Neurodevelopmental Pathology*, Annual Review of Neuroscience. [annualreviews.org](https://www.annualreviews.org/doi/10.1146/annurev-neuro-100419-100636). The neural circuits behind feeding.

**Dynamic Systems Theory ([T-M2](../theories.md#t-m2-dynamic-systems-theory)):**

5. Smith and Thelen (2003), *Development as a dynamic system*. DOI [10.1016/S1364-6613(03)00156-6](https://doi.org/10.1016/S1364-6613(03)00156-6) (`dst-tics-2003`).
6. Spencer et al. (2011), *Twenty Years and Going Strong: A Dynamic Systems Revolution in Motor and Cognitive Development*. DOI [10.1111/j.1750-8606.2011.00194.x](https://doi.org/10.1111/j.1750-8606.2011.00194.x) (`spencer-dynamic`). T-M2's source.
7. Spencer et al. (2012), *Contributions of dynamic systems theory to cognitive development*. DOI [10.1016/j.cogdev.2012.07.006](https://doi.org/10.1016/j.cogdev.2012.07.006) (`spencer-contributions`). Background for DST.
8. Samuelson et al. (2015), *Grounding Cognitive-Level Processes in Behavior: The View From Dynamic Systems Theory*. DOI [10.1111/tops.12129](https://doi.org/10.1111/tops.12129) (`samuelson-grounding`).
9. Goldfield (2007), *A Dynamical Systems Approach to Infant Oral Feeding and Dysphagia: From Model System to Therapeutic Medical Device*. DOI [10.1080/10407410709336949](https://doi.org/10.1080/10407410709336949) (`goldfield-dysphagia`). Background for the time course of sucking, swallowing and breathing.
10. Goldfield et al. (2017), *Neonatal Feeding Behavior as a Complex Dynamical System*. DOI [10.1055/s-0037-1599105](https://doi.org/10.1055/s-0037-1599105) (`goldfield-neonatal`). How newborn feeding can be seen in terms of DST.
11. Erlhagen and Schöner (2002), *Dynamic field theory of movement preparation*. DOI [10.1037/0033-295X.109.3.545](https://doi.org/10.1037/0033-295X.109.3.545) (`erlhagen-dft`). Dynamic field theory (DFT) is one way to build a DST controller.
12. *Using dynamic field theory to rethink infant habituation*. [PubMed](https://pubmed.ncbi.nlm.nih.gov/16637762/) (`dft-habituation`). A worked example of a DFT model of infant behavior.
13. Lomp et al. (2016), *Developing Dynamic Field Theory Architectures for Embodied Cognitive Systems with cedar*. DOI [10.3389/fnbot.2016.00014](https://doi.org/10.3389/fnbot.2016.00014) (`lomp-architectures`). Software for building DFT controllers. Open access.
14. Sandamirskaya (2014), *Dynamic neural fields as a step toward cognitive neuromorphic architectures*. DOI [10.3389/fnins.2013.00276](https://doi.org/10.3389/fnins.2013.00276) (`sandamirskaya-neuromorphic`). Dynamic neural fields on neuromorphic hardware. Open access.
15. Tekülve and Schöner (2024), *Neural Dynamic Principles for an Intentional Embodied Agent*. DOI [10.1111/cogs.13491](https://doi.org/10.1111/cogs.13491) (`tekulve-intentional`). A robotic agent run entirely by neural dynamics.
16. Martin et al. (2019), *A process account of the uncontrolled manifold structure of joint space variance in pointing movements*. DOI [10.1007/s00422-019-00794-w](https://doi.org/10.1007/s00422-019-00794-w) (`martin-manifold`). A neural dynamic model of an arm with more joints than the task needs, as a tongue has.
17. Aerdker et al. (2022), *Habituation and Dishabituation in Motor Behavior: Experiment and Neural Dynamic Model*. DOI [10.3389/fpsyg.2022.717669](https://doi.org/10.3389/fpsyg.2022.717669) (`aerdker-habituation`). An experiment with infants, and the DFT model that explains it. Open access.

**Neuronal Group Selection Theory ([T-M3](../theories.md#t-m3-neuronal-group-selection-theory)):**

18. Edelman (1993), *Neural Darwinism: Selection and reentrant signaling in higher brain function*. DOI [10.1016/0896-6273(93)90304-a](https://doi.org/10.1016/0896-6273(93)90304-a) (`edelman-darwinism`). The theory NGST grew from.
19. Hadders-Algra (2000), *The Neuronal Group Selection Theory: a framework to explain variation in normal motor development*. DOI [10.1111/j.1469-8749.2000.tb00714.x](https://doi.org/10.1111/j.1469-8749.2000.tb00714.x) (`haddersalgra-ngst`). T-M3's source.
20. Hadders-Algra (2010), *Variation and Variability: Key Words in Human Motor Development*. DOI [10.2522/ptj.20100006](https://doi.org/10.2522/ptj.20100006) (`haddersalgra-variation`).
21. Hadders-Algra et al. (1996), *Ontogeny of postural adjustments during sitting in infancy: variation, selection and modulation*. DOI [10.1113/jphysiol.1996.sp021382](https://doi.org/10.1113/jphysiol.1996.sp021382) (`haddersalgra-ontogeny`). Tests, in infants, whether posture develops by selection from an innate repertoire.
22. Hadders-Algra et al. (1996), *Training affects the development of postural adjustments in sitting infants*. DOI [10.1113/jphysiol.1996.sp021383](https://doi.org/10.1113/jphysiol.1996.sp021383) (`haddersalgra-training`). Daily practice speeds up the selection, which is the kind of evidence that would separate practice from maturation in feeding (open question 10).
23. Van Balen et al. (2012), *Development of postural adjustments during reaching in typically developing infants from 4 to 18 months*. DOI [10.1007/s00221-012-3121-9](https://doi.org/10.1007/s00221-012-3121-9) (`vanbalen-reaching`). Variation, and some selection, in posture while reaching.

**Reinforcement from Sensorimotor Predictability ([T-M4](../theories.md#t-m4-reinforcement-from-sensorimotor-predictability)):**

24. Ravid-Roth et al. (2025), *Learning to move, moving to learn: A quarter century of insights into infant motor development*. DOI [10.1016/j.infbeh.2025.102131](https://doi.org/10.1016/j.infbeh.2025.102131) (`ravidroth-learning`). T-M4's source, and the paper that proposes RSP for infants. Open access.
25. Hemed et al. (2022), *Motivation(s) from control: response-effect contingency and confirmation of sensorimotor predictions reinforce different levels of selection*. DOI [10.1007/s00221-022-06345-3](https://doi.org/10.1007/s00221-022-06345-3) (`hemed-motivation`). The work with adults that RSP comes from.
26. Karsh (2026), *How agency shapes behavior and performance: the triple impact of control-feedback on stimulus-response learning, motor reinforcement, and motivated action selection*. DOI [10.3389/fpsyg.2026.1730025](https://doi.org/10.3389/fpsyg.2026.1730025) (`karsh-agency`). The same. Open access.
27. Spisak et al. (2026), *A Computational Model of Infant Sensorimotor Exploration in the Mobile Paradigm*. DOI [10.1109/tcds.2025.3635281](https://doi.org/10.1109/tcds.2025.3635281) (`spisak-mobile`). The nearest thing here to a ready-made RSP controller. Open access.
28. Kuniyoshi (2019), *Fusing autonomy and sociality via embodied emergence and development of behaviour and cognition from fetal period*. DOI [10.1098/rstb.2018.0031](https://doi.org/10.1098/rstb.2018.0031) (`kuniyoshi-fetal`). A simulated fetus that develops organized movement with no built-in goals or rewards. Open access.

### BabyBot and supporting references

The robot we start from, and the newborn feeding it has to reproduce.

29. [R2](../robotics.md#r2-babybot): Dai et al. (2025), *BabyBot: Robot with infant-like feeding behaviours and developmental oral skills*. DOI [10.1038/s44182-025-00026-3](https://doi.org/10.1038/s44182-025-00026-3) (`dai-babybot`). The oral cavity and feeding behaviors to reproduce. Open access.

**Sucking and swallowing.** If you only read one, make it Qureshi et al. (2002), the candidate gold standard.

30. [F-M15](../../requirements/research/motor.md#f-m15-suck-and-swallow-rhythm-in-the-first-month): Qureshi et al. (2002), *Changes in rhythmic suckle feeding patterns in term infants in the first month of life*. DOI [10.1111/j.1469-8749.2002.tb00256.x](https://doi.org/10.1111/j.1469-8749.2002.tb00256.x) (`qureshi-suckle`). Suck and swallow rhythm over the first month.
31. [F-M16](../../requirements/research/motor.md#f-m16-preterm-suck-rhythm-matures-with-age): Gewolb et al. (2001), *Developmental patterns of rhythmic suck and swallow in preterm infants*. DOI [10.1111/j.1469-8749.2001.tb00381.x](https://doi.org/10.1111/j.1469-8749.2001.tb00381.x) (`gewolb-rhythmic`). The same, in preterm infants.
32. [F-M18](../../requirements/research/motor.md#f-m18-milk-transfer-in-preterm-infants): Lau et al. (2003), *Coordination of suck-swallow and swallow respiration in preterm infants*. DOI [10.1111/j.1651-2227.2003.tb00607.x](https://doi.org/10.1111/j.1651-2227.2003.tb00607.x) (`lau-coordination`). How preterm infants come to take milk faster.
33. Amaizu et al. (2008), *Maturation of oral feeding skills in preterm infants*. DOI [10.1111/j.1651-2227.2007.00548.x](https://doi.org/10.1111/j.1651-2227.2007.00548.x) (`amaizu-maturation`). The parts of feeding mature at different rates. Supports [F-M18](../../requirements/research/motor.md#f-m18-milk-transfer-in-preterm-infants).
34. [F-M23](../../requirements/research/motor.md#f-m23-vacuum-and-tongue-movement-in-breastfeeding): Geddes et al. (2008), *Tongue movement and intra-oral vacuum in breastfeeding infants*. DOI [10.1016/j.earlhumdev.2007.12.008](https://doi.org/10.1016/j.earlhumdev.2007.12.008) (`geddes-tongue`). How the tongue makes the suction.
35. [F-M23](../../requirements/research/motor.md#f-m23-vacuum-and-tongue-movement-in-breastfeeding): Elad et al. (2014), *Biomechanics of milk extraction during breast-feeding*. DOI [10.1073/pnas.1319798111](https://doi.org/10.1073/pnas.1319798111) (`elad-biomechanics`). How a baby feeds on a nipple.
36. [F-M24](../../requirements/research/motor.md#f-m24-non-nutritive-sucking-at-birth): Vijay et al. (2023), *Profiling non-nutritive sucking skills in full-term and preterm neonates*. DOI [10.1186/s43163-023-00550-9](https://doi.org/10.1186/s43163-023-00550-9) (`vijay-nonnutritive`). Sucking without liquid. Open access.
37. [F-M27](../../requirements/research/motor.md#f-m27-sucking-develops-in-stages): Lau et al. (2000), *Characterization of the developmental stages of sucking in preterm infants during bottle feeding*. DOI [10.1080/080352500750043765](https://doi.org/10.1080/080352500750043765) (`lau-stages`). The order in which suction and expression develop.
38. Lau et al. (1997), *Oral feeding in low birth weight infants*. DOI [10.1016/s0022-3476(97)70240-3](https://doi.org/10.1016/s0022-3476(97)70240-3) (`lau-lowbirthweight`). Feeding can succeed without the term sucking pattern. Supports [F-M27](../../requirements/research/motor.md#f-m27-sucking-develops-in-stages).
39. [F-M28](../../requirements/research/motor.md#f-m28-preterm-feeding-efficiency-and-experience): Casaer et al. (1982), *Feeding behaviour in preterm neonates*. DOI [10.1016/0378-3782(82)90035-4](https://doi.org/10.1016/0378-3782(82)90035-4) (`casaer-feeding`). Feeding experience and feeding efficiency.
40. [F-M29](../../requirements/research/motor.md#f-m29-feeding-experience-predicts-preterm-feeding): Pickler et al. (2006), *Relationship of the first suck burst to feeding outcomes in preterm infants*. DOI [10.1097/00005237-200604000-00010](https://doi.org/10.1097/00005237-200604000-00010) (`pickler-firstburst`). Feeding experience predicts how well a feed goes. Free to read on PubMed Central.
41. [F-M31](../../requirements/research/motor.md#f-m31-sucking-bursts-lengthen-over-six-months): Taki et al. (2010), *Maturational changes in the feeding behaviour of infants - a comparison between breast-feeding and bottle-feeding*. DOI [10.1111/j.1651-2227.2009.01498.x](https://doi.org/10.1111/j.1651-2227.2009.01498.x) (`taki-maturational`). Sucking bursts from 1 to 6 months.
42. [F-M32](../../requirements/research/motor.md#f-m32-newborns-control-the-shape-of-a-suck): Craig and Lee (1999), *Neonatal control of nutritive sucking pressure: evidence for an intrinsic τ-guide*. DOI [10.1007/s002210050634](https://doi.org/10.1007/s002210050634) (`craig-tauguide`). The shape of a single suck.
43. [F-M33](../../requirements/research/motor.md#f-m33-preterm-infants-suck-more-weakly-than-term-infants): Jain et al. (1987), *Energetics and mechanics of nutritive sucking in the preterm and term neonate*. DOI [10.1016/s0022-3476(87)80213-5](https://doi.org/10.1016/s0022-3476(87)80213-5) (`jain-energetics`). Pressure, volume and work per suck, preterm against term.
44. [F-M33](../../requirements/research/motor.md#f-m33-preterm-infants-suck-more-weakly-than-term-infants): Medoff-Cooper et al. (1989), *Neonatal sucking as a clinical assessment tool: preliminary findings*. [PubMed](https://pubmed.ncbi.nlm.nih.gov/2717440/) (`medoffcooper-tool`). The same comparison, with more infants.
45. Medoff-Cooper et al. (2010), *Sucking patterns and behavioral state in 1- and 2-day-old full-term infants*. DOI [10.1111/j.1552-6909.2010.01173.x](https://doi.org/10.1111/j.1552-6909.2010.01173.x) (`medoffcooper-state`). Sucking on the first and second days of life. Supports [F-M15](../../requirements/research/motor.md#f-m15-suck-and-swallow-rhythm-in-the-first-month). Free to read on PubMed Central.
46. McGowan et al. (1991), *Developmental patterns of normal nutritive sucking in infants*. DOI [10.1111/j.1469-8749.1991.tb14798.x](https://doi.org/10.1111/j.1469-8749.1991.tb14798.x) (`mcgowan-patterns`). Sucking from 1.5 to 11.5 months. Supports [F-M15](../../requirements/research/motor.md#f-m15-suck-and-swallow-rhythm-in-the-first-month).
47. Lang et al. (2011), *Quantification of intraoral pressures during nutritive sucking: methods with normal infants*. DOI [10.1007/s00455-010-9305-1](https://doi.org/10.1007/s00455-010-9305-1) (`lang-orometer`). Ten measures of sucking in 91 term infants. Supports [F-M15](../../requirements/research/motor.md#f-m15-suck-and-swallow-rhythm-in-the-first-month).
48. Sameroff (1968), *The components of sucking in the human newborn*. DOI [10.1016/0022-0965(68)90106-9](https://doi.org/10.1016/0022-0965(68)90106-9) (`sameroff-components`). Not yet read. Tamilia et al. cite it for infants changing how they suck when the way milk is delivered changes, so it may bear on learning (open question 10).
49. Wolff (1968), *The serial organization of sucking in the young infant*. [PubMed](https://pubmed.ncbi.nlm.nih.gov/4235770/) (`wolff-serial`). Not yet read. The source of the 1 Hz suck rhythm that Tamilia et al. give.
50. Medoff-Cooper (1991), *Changes in nutritive sucking patterns with increasing gestational age*. DOI [10.1097/00006199-199107000-00015](https://doi.org/10.1097/00006199-199107000-00015) (`medoffcooper-changes`). Not yet read. Sucking by gestational age.
51. Scherman et al. (2018), *Quantification of nutritive sucking among preterm and full-term infants*. DOI [10.2147/rrn.s165421](https://doi.org/10.2147/rrn.s165421) (`scherman-quantification`). Preterm infants catch up at about 40 weeks PMA. Checks [F-M33](../../requirements/research/motor.md#f-m33-preterm-infants-suck-more-weakly-than-term-infants).
52. Capilouto et al. (2019), *A comparison of the nutritive sucking performance of full term and preterm neonates at hospital discharge: A prospective study*. DOI [10.1016/j.earlhumdev.2019.05.007](https://doi.org/10.1016/j.earlhumdev.2019.05.007) (`capilouto-comparison`). Term infants suck more slowly: disagrees with [F-M33](../../requirements/research/motor.md#f-m33-preterm-infants-suck-more-weakly-than-term-infants).
53. Pineda et al. (2019), *Non-Nutritive Sucking in the Preterm Infant*. DOI [10.1055/s-0038-1667289](https://doi.org/10.1055/s-0038-1667289) (`pineda-nonnutritive`). Sucking without milk, week by week in preterm infants. Extends [F-M24](../../requirements/research/motor.md#f-m24-non-nutritive-sucking-at-birth).
54. Martens et al. (2020), *Changes in non-nutritive suck between 3 and 12 months*. DOI [10.1016/j.earlhumdev.2020.105141](https://doi.org/10.1016/j.earlhumdev.2020.105141) (`martens-changes`). The same, from 3 to 12 months. Extends [F-M24](../../requirements/research/motor.md#f-m24-non-nutritive-sucking-at-birth).
55. Geddes et al. (2017), *Characterisation of sucking dynamics of breastfeeding preterm infants: a cross sectional study*. DOI [10.1186/s12884-017-1574-3](https://doi.org/10.1186/s12884-017-1574-3) (`geddes-preterm`). Preterm infants also make suction by lowering the tongue. Supports [F-M23](../../requirements/research/motor.md#f-m23-vacuum-and-tongue-movement-in-breastfeeding). Open access.
56. Hübl et al. (2020), *Sucking patterns are not predictive of further feeding development in healthy preterm infants*. DOI [10.1016/j.infbeh.2019.101412](https://doi.org/10.1016/j.infbeh.2019.101412) (`hubl-predictive`). Experience goes with time on tube feeding, not with the sucking pattern. Supports [F-M29](../../requirements/research/motor.md#f-m29-feeding-experience-predicts-preterm-feeding).

**Sucking, swallowing and breathing together:**

57. [F-M2](../../requirements/research/motor.md#f-m2-breathing-sucking-and-swallowing): Vice and Gewolb (2008), *Respiratory patterns and strategies during feeding in preterm infants*. DOI [10.1111/j.1469-8749.2008.02065.x](https://doi.org/10.1111/j.1469-8749.2008.02065.x) (`vice-respiratory`). The finding that P1-BP1 tests.
58. Gewolb and Vice (2006), *Maturational changes in the rhythms, patterning, and coordination of respiration and swallow during feeding in preterm and term infants*. DOI [10.1017/S001216220600123X](https://doi.org/10.1017/S001216220600123X) (`gewolb-maturational`). [F-M2](../../requirements/research/motor.md#f-m2-breathing-sucking-and-swallowing)'s quantitative companion. P1-BP1 takes its O1-O3 statistics from it.
59. Bamford et al. (1992), *The Relationship between Rhythmic Swallowing and Breathing during Suckle Feeding in Term Neonates*. DOI [10.1203/00006450-199206000-00016](https://doi.org/10.1203/00006450-199206000-00016) (`bamford-swallowing`). The term counterpart to [F-M2](../../requirements/research/motor.md#f-m2-breathing-sucking-and-swallowing).
60. Qureshi et al. (1999), *Changes in Rhythmic Swallow Patterns and Swallow-Breath Interactions during Suckle Feeding in Term Infants during the First Month of Life*. DOI [10.1203/00006450-199904020-01304](https://doi.org/10.1203/00006450-199904020-01304) (`qureshi-swallow`). Conference abstract. Cited by P1-BP1 for its margins.
61. [F-M17](../../requirements/research/motor.md#f-m17-swallowing-moves-to-the-end-of-inspiration): Mizuno and Ueda (2003), *The maturation and coordination of sucking, swallowing, and respiration in preterm infants*. DOI [10.1067/mpd.2003.mpd0312](https://doi.org/10.1067/mpd.2003.mpd0312) (`mizuno-maturation`). Where swallows fall in the breathing cycle as preterm infants mature.
62. Bu'Lock et al. (1990), *Development of co-ordination of sucking, swallowing and breathing: ultrasound study of term and preterm infants*. DOI [10.1111/j.1469-8749.1990.tb08427.x](https://doi.org/10.1111/j.1469-8749.1990.tb08427.x) (`bulock-coordination`). Tongue movement by gestational age. Supports [F-M17](../../requirements/research/motor.md#f-m17-swallowing-moves-to-the-end-of-inspiration).
63. [F-M20](../../requirements/research/motor.md#f-m20-swallowing-and-breathing-over-the-first-year): Kelly et al. (2007), *The first year of human life: coordinating respiration and nutritive swallowing*. DOI [10.1007/s00455-006-9038-3](https://doi.org/10.1007/s00455-006-9038-3) (`kelly-firstyear`). Where swallows fall over the first year, in term infants.
64. [F-M19](../../requirements/research/motor.md#f-m19-breathing-is-reduced-during-bottle-feeding): Koenig et al. (1990), *Coordination of breathing, sucking, and swallowing during bottle feedings in human infants*. DOI [10.1152/jappl.1990.69.5.1623](https://doi.org/10.1152/jappl.1990.69.5.1623) (`koenig-coordination`). What feeding does to breathing.
65. Craig et al. (1999), *Modulations in breathing patterns during intermittent feeding in term infants and preterm infants with bronchopulmonary dysplasia*. DOI [10.1111/j.1469-8749.1999.tb00665.x](https://doi.org/10.1111/j.1469-8749.1999.tb00665.x) (`craig-modulations`). Breathing in the pauses between sucking bursts. Supports [F-M19](../../requirements/research/motor.md#f-m19-breathing-is-reduced-during-bottle-feeding).
66. [F-M21](../../requirements/research/motor.md#f-m21-breastfeeding-compared-with-bottle-feeding): Goldfield et al. (2006), *Coordination of sucking, swallowing, and breathing and oxygen saturation during early infant breast-feeding and bottle-feeding*. DOI [10.1203/01.pdr.0000238378.24238.9d](https://doi.org/10.1203/01.pdr.0000238378.24238.9d) (`goldfield-coordination`). The effect of the bottle.
67. [F-M22](../../requirements/research/motor.md#f-m22-nutritive-and-non-nutritive-sucking): Sakalidis et al. (2012), *Oxygen saturation and suck-swallow-breathe coordination of term infants during breastfeeding and feeding from a teat releasing milk only with vacuum*. DOI [10.1155/2012/130769](https://doi.org/10.1155/2012/130769) (`sakalidis-teat`). The effect of milk flow. Open access.
68. Mizuno et al. (2002), *Effects of Different Fluids on the Relationship between Swallowing and Breathing during Nutritive Sucking in Neonates*. DOI [10.1159/000047183](https://doi.org/10.1159/000047183) (`mizuno-fluids`). The effect of the fluid. P1-BP1's E-M?-1.
69. [F-M25](../../requirements/research/motor.md#f-m25-faster-milk-flow-changes-sucking-and-breathing): Al-Sayed et al. (1994), *Ventilatory sparing strategies and swallowing pattern during bottle feeding in human infants*. DOI [10.1152/jappl.1994.77.1.78](https://doi.org/10.1152/jappl.1994.77.1.78) (`alsayed-sparing`). What infants do when milk flows faster.
70. [F-M26](../../requirements/research/motor.md#f-m26-milk-flow-in-preterm-infants): Mathew (1991), *Breathing patterns of preterm infants during bottle feeding: Role of milk flow*. DOI [10.1016/s0022-3476(05)83056-2](https://doi.org/10.1016/s0022-3476(05)83056-2) (`mathew-milkflow`). The same question, in preterm infants.
71. [F-M30](../../requirements/research/motor.md#f-m30-swallowing-pauses-shorten-with-gestation): Hanlon et al. (1997), *Deglutition apnoea as indicator of maturation of suckle feeding in bottle-fed preterm infants*. DOI [10.1111/j.1469-8749.1997.tb07482.x](https://doi.org/10.1111/j.1469-8749.1997.tb07482.x) (`hanlon-apnoea`). Breathing pauses for swallowing, by gestation and experience.
72. Fadavi et al. (1997), *Mechanics and energetics of nutritive sucking: a functional comparison of commercially available nipples*. DOI [10.1016/s0022-3476(97)80016-9](https://doi.org/10.1016/s0022-3476(97)80016-9) (`fadavi-nipples`). Four nipples, assigned at random. Supports [F-M21](../../requirements/research/motor.md#f-m21-breastfeeding-compared-with-bottle-feeding).
73. Cresi et al. (2024), *Effects of a valved infant-bottle with ergonomic teat on the coordination of sucking, swallowing, and respiration in late-preterm infants. The Safe Oral Feeding randomized Trial*. DOI [10.3389/fped.2024.1309923](https://doi.org/10.3389/fped.2024.1309923) (`cresi-valved`). A randomized trial of two bottles. Supports [F-M21](../../requirements/research/motor.md#f-m21-breastfeeding-compared-with-bottle-feeding). Open access.
74. Lagarde et al. (2019), *Adaptive capacity of 2- to 5-month-old infants to the flow, shape, and flexibility of different teats during bottle feeding: a cross-sectional study*. DOI [10.1186/s12887-019-1859-y](https://doi.org/10.1186/s12887-019-1859-y) (`lagarde-adaptive`). How 2- to 5-month-olds adapt to two teats. Supports [F-M25](../../requirements/research/motor.md#f-m25-faster-milk-flow-changes-sucking-and-breathing). Open access.
75. Kennedy et al. (2025), *Infant pigs demonstrate motor adaptation across multiple physiologic functions during feeding in response to dynamic changes in milk flow rate*. DOI [10.1152/japplphysiol.00552.2025](https://doi.org/10.1152/japplphysiol.00552.2025) (`kennedy-flowrate`). Milk flow changed within a feed, in infant pigs. Supports [F-M25](../../requirements/research/motor.md#f-m25-faster-milk-flow-changes-sucking-and-breathing).

### Robotics papers

76. [R6](../robotics.md#r6-a-soft-robotic-tongue-mechatronic-design-and-surface-reconstruction): Lu et al. (2017), *A Soft Robotic Tongue—Mechatronic Design and Surface Reconstruction*. DOI [10.1109/TMECH.2017.2748606](https://doi.org/10.1109/TMECH.2017.2748606) (`lu-tongue`). A pneumatic soft tongue made from 3D-printed molds: a candidate for how to actuate and manufacture ours.
77. [R1](../robotics.md#r1-soft-robotic-tongue): Krisdityawan et al., *Soft Robotic Tongue Mimicking English Pronunciation Movements 2 Report: Fabrication and Experimental Evaluation*. DOI [10.5220/0012207800003543](https://doi.org/10.5220/0012207800003543) (`krisdityawan-tongue`). Another soft tongue, for speech.
78. [Soft Robotics Toolkit](https://softroboticstoolkit.com/). For low-volume soft robotics manufacturing.
79. [R4](../robotics.md#r4-musculoskeletal-robots): Richter et al., *Musculoskeletal Robots: Scalability in Neural Control*. DOI [10.1109/MRA.2016.2535081](https://doi.org/10.1109/MRA.2016.2535081) (`richter-musculoskeletal`). Motors that mimic muscles: an alternative to pneumatics (open question 7).
80. [R5](../robotics.md#r5-series-elastic-cable-actuator-based-on-the-hill-muscle-model): Su et al., *Design and Control of a Nonlinear Series Elastic Cable Actuator Based on the Hill Muscle Model*. DOI [10.3390/act11030068](https://doi.org/10.3390/act11030068) (`su-cable`). The same.
81. [Hill model of muscle contraction](https://en.wikipedia.org/wiki/Hill%27s_muscle_model). Background for the two above.
82. [R3](../robotics.md#r3-human-robot-facial-coexpression): Hu et al., *Human-robot facial coexpression*. DOI [10.1126/scirobotics.adi4724](https://doi.org/10.1126/scirobotics.adi4724) (`hu-coexpression`). A soft robotic face: for P2, so for how the oral cavity is extended to lips.

### Physiological dimensions papers

How big a newborn's oral cavity is, and so how big ours has to be to be admissible. The numbers are in
[Physiological constraints](../../requirements/research/motor.md#physiological-constraints).

83. Koren et al. (2023), *Fetal Micro and Macroglossia: Defining Normal Fetal Tongue Size*. DOI [10.1002/jum.15983](https://doi.org/10.1002/jum.15983) (`koren-tongue`). Tongue, up to 40 weeks. Open access.
84. Siebert (1985), *A morphometric study of normal and abnormal fetal to childhood tongue size*. DOI [10.1016/0003-9969(85)90072-x](https://doi.org/10.1016/0003-9969(85)90072-x) (`siebert-tongue`). Tongue, from fetus to childhood.
85. Willershausen et al. (2024), *Evaluation of hard palate and cleft morphology in neonates with Pierre Robin sequence and cleft palate only*. DOI [10.1111/ocr.12818](https://doi.org/10.1111/ocr.12818) (`willershausen-palate`). Hard palate. Use only the control group.
86. Hohoff et al. (2005), *Palatal development of preterm and low birthweight infants compared to term infants - What do we know? Part 1: The palate of the term newborn*. DOI [10.1186/1746-160X-1-8](https://doi.org/10.1186/1746-160X-1-8) (`hohoff-palate`). Palate. Open access.
87. Sistenich et al. (2022), *Conformity between Pacifier Design and Palate Shape in Preterm and Term Infants Considering Age-Specific Palate Size, Facial Profile and Lip Thickness*. DOI [10.3390/children9060773](https://doi.org/10.3390/children9060773) (`sistenich-pacifier`). Palate and lips. Open access.
88. Vorperian et al. (2009), *Anatomic development of the oral and pharyngeal portions of the vocal tract: An imaging study*. DOI [10.1121/1.3075589](https://doi.org/10.1121/1.3075589) (`vorperian-vocaltract`). Oral cavity and throat, for this project and the vocal tract (P3).
89. Ingawalé and Goswami (2012), *Biomechanics of the Temporomandibular Joint*. DOI [10.5772/33702](https://doi.org/10.5772/33702) (`ingawale-tmj`). How the jaw moves.
90. García Santos et al. (2018), *Tracking the glossopharyngeal nerve pathway through anatomical references in cross-sectional imaging techniques: a pictorial review*. DOI [10.1007/s13244-018-0630-5](https://doi.org/10.1007/s13244-018-0630-5) (`garciasantos-glossopharyngeal`). The nerve that senses the gag reflex. Open access.
91. Sivakumar and Prabhu (2023), *Physiology, Gag Reflex*. [ncbi.nlm.nih.gov/books/NBK554502/](https://www.ncbi.nlm.nih.gov/books/NBK554502/) (`sivakumar-gagreflex`). What triggers the gag reflex, and its nerves. Free to read.
92. [*Mechanics of human voice production and control*](https://pubs.aip.org/jasa/article/140/4/2614/920673/Mechanics-of-human-voice-production-and-control), Journal of the Acoustical Society of America. For extending the oral cavity to a vocal tract (P3).

### TODO: still to find

- The volume of a newborn's oral cavity, and the size of the jaw: no source found yet.
- The newborn rooting reflex, for a new finding.
- How soft actuators wear and fail (fatigue, failure modes), for the reliability deliverable.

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
      potentially following BabyBot's design).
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

1. **Review.**
    - Review the literature as alluded to above.
1. **Design.**
    - Design the oral cavity's organic structure (no interfaces for mechanical or electrical components - just the cavity based on newborn infant dimensions).
    - Design the pneumatic tongue
    - Design the whole contraption together including interfaces
1. **Mechanical prototype.**
    - Implement the designed mechanical stackup, using BabyBot's process
    - Adapt the prototype for manufacturability, cost, reliability, and replaceability.
1. **Electronics, firmware, and driver.**
    - Actuation and sensing electronics.
    - The MCU selection and firmware
    - Driver
    - Interface
    - API client
    - CLI module, all built and with tests in Artie Tool
1. **Engineering validation.**
    - Reproduce BabyBot's published results satisfactorily
    - Release Artie Framework: Artie Aardvark
1. **Mechanisms.**
    - Design and build the controllers according to the three motor development theories, listing every free parameter along with the choices made
1. **Freeze the protocol and try to register a report.**
    - Resolve every *TODO* in [P1-BP1](#p1-bp1-plausibility-protocol-for-f-m2)
    - Add its experiments, the newborn-feeding v1 benchmark, and `protocols/P1-BP1.yaml` to [ArtieExperiments](https://github.com/ArtieBots/ArtieExperiments)
1. **Run the experiments.**
    - Tune each controller's free parameters on the calibration experimental data, freeze them, then run every individual through the test experiments once.
1. **Claims.**
    - Test *Claims 0* through *Claims 3* for each controller.
    - Compare them using *Claim 4*'s method.
    - Write up each controller's [plausibility profile](../research-process.md#reporting-the-plausibility-profile) and the result bundle.
1. **Write-up.**
    - Write up the publication.
1. **Submit for publication.**
    - To ICDL 2028 (see [Publication venues](#publication-venues)).

## Projects this one unlocks

See the [roadmap](./README.md#roadmap).

| Project | Why it needs P1 |
|---|---|
| P2: Facial muscles | Reuses P1's soft robotics manufacturing process and its control mechanism, extended to more muscles. The lips close the oral cavity P1 builds, which is what makes sucking-based paradigms (such as the preferential sucking paradigm) possible. |
| P3: Vocal tract | The oral cavity and tongue are the vocal tract's articulators, so P3 extends P1's hardware rather than starting over, and builds on its motor control findings. |
| P4: Neck and shoulders | Takes the motor control approach P1 settles on (and its framework support: driver, interface, experiments) to larger muscle groups. The head's final layout - P1's oral cavity and P2's face - sets what the neck has to carry. |

## Apparatus by finding

What each [candidate finding](#outputs) needs the robot and its test rig to have, from each finding's paradigm in
[motor.md](../../requirements/research/motor.md). The papers for F-M17, F-M18, F-M19, F-M20, F-M23 and F-M25 to F-M33 are described there
from their abstracts only, so their exact instruments (Lau et al.'s measure of expression, for example) should be checked
against the full texts before a build is committed to.

| Finding | Pressure-sensing nipple | Milk flow and volume | Swallow (pharynx) | Airway (breathing, closed by the swallow) | Other nipples | Tongue-shape sensing | Oxygen saturation |
|---|---|---|---|---|---|---|---|
| [F-M24](../../requirements/research/motor.md#f-m24-non-nutritive-sucking-at-birth) (Vijay et al., no liquid) | ✓ (a finger) | | | | | | |
| [F-M15](../../requirements/research/motor.md#f-m15-suck-and-swallow-rhythm-in-the-first-month) (Qureshi et al.) | ✓ | ✓ (ml per suck) | ✓ | | | | |
| [F-M16](../../requirements/research/motor.md#f-m16-preterm-suck-rhythm-matures-with-age) (Gewolb et al.) | ✓ | ✓ | ✓ | | | | |
| [F-M18](../../requirements/research/motor.md#f-m18-milk-transfer-in-preterm-infants) (Lau et al.) | ✓ (plus expression) | ✓ (ml/min) | ✓ | ✓ | | | |
| [F-M2](../../requirements/research/motor.md#f-m2-breathing-sucking-and-swallowing) (Vice and Gewolb) | ✓ | ✓ | ✓ | ✓ | | | |
| [F-M17](../../requirements/research/motor.md#f-m17-swallowing-moves-to-the-end-of-inspiration) (Mizuno and Ueda) | ✓ | ✓ (only while sucking) | ✓ | ✓ | | | |
| [F-M19](../../requirements/research/motor.md#f-m19-breathing-is-reduced-during-bottle-feeding) (Koenig et al.) | ✓ | ✓ (and dry) | ✓ | ✓ | | | |
| [F-M20](../../requirements/research/motor.md#f-m20-swallowing-and-breathing-over-the-first-year) (Kelly et al.) | ✓ | ✓ | ✓ | ✓ | | | |
| [F-M21](../../requirements/research/motor.md#f-m21-breastfeeding-compared-with-bottle-feeding) (Goldfield et al.) | ✓ | ✓ | ✓ (swallow sounds) | ✓ | Breast; soft- and hard-walled bottles | | ✓ |
| [F-M22](../../requirements/research/motor.md#f-m22-nutritive-and-non-nutritive-sucking) (Sakalidis et al.) | ✓ | ✓ (only while sucking) | ✓ | ✓ | Breast; vacuum-only teat | (to tell whether milk flows) | ✓ |
| [F-M23](../../requirements/research/motor.md#f-m23-vacuum-and-tongue-movement-in-breastfeeding) (Geddes et al.; Elad et al.) | ✓ (size of the vacuum) | ✓ | | | Breast | ✓ | |
| [F-M25](../../requirements/research/motor.md#f-m25-faster-milk-flow-changes-sucking-and-breathing) (Al-Sayed et al.) | ✓ | ✓ (flow set by the experimenter) | ✓ | ✓ | | | |
| [F-M26](../../requirements/research/motor.md#f-m26-milk-flow-in-preterm-infants) (Mathew) | ✓ | ✓ | | ✓ | Low- and high-flow | | |
| [F-M27](../../requirements/research/motor.md#f-m27-sucking-develops-in-stages) (Lau et al.) | ✓ (plus expression) | ✓ (ml/min) | | | | | |
| [F-M28](../../requirements/research/motor.md#f-m28-preterm-feeding-efficiency-and-experience) (Casaer et al.) | | ✓ (ml/min) | | | | | |
| [F-M29](../../requirements/research/motor.md#f-m29-feeding-experience-predicts-preterm-feeding) (Pickler et al.) | ✓ (they used chin movement) | ✓ (ml/min) | | | | | |
| [F-M30](../../requirements/research/motor.md#f-m30-swallowing-pauses-shorten-with-gestation) (Hanlon et al.) | | ✓ | ✓ | ✓ | | | |
| [F-M31](../../requirements/research/motor.md#f-m31-sucking-bursts-lengthen-over-six-months) (Taki et al.) | ✓ | ✓ | | | Breast | | |
| [F-M32](../../requirements/research/motor.md#f-m32-newborns-control-the-shape-of-a-suck) (Craig and Lee) | ✓ (the shape of each suck) | ✓ | | | | | |
| [F-M33](../../requirements/research/motor.md#f-m33-preterm-infants-suck-more-weakly-than-term-infants) (Jain et al.; Medoff-Cooper et al.) | ✓ | ✓ (per suck) | | | | | |

### Build-outs

Each build-out adds to the one before it.

- **A. Dry suck rig**: the tongue, the oral cavity, and a pressure-sensing nipple or finger. Covers F-M24 only. Vijay
  et al. scored sucking by eye with a clinical checklist, so the robot's pressure trace has to be mapped onto the
  checklist's bursts, sucks per burst and pauses.
- **B. Wet rig**: A, plus a milk reservoir with flow measurement and a swallow (a pharynx with a pressure sensor, as the
  infant studies use). Covers F-M15, F-M16, F-M27, F-M28, F-M29,
  F-M32 and F-M33, the milk-transfer half of F-M18, and the bottle-fed half of F-M31. F-M27 (and F-M18) also need
  expression measured apart from suction. F-M2 cannot be tested on it.
- **C. Wet rig with an airway**: B, plus a breathing pump, an airflow sensor at the nose, and an airway that the swallow
  closes. Covers everything in B, plus F-M2, F-M17, F-M18, F-M19, F-M20, F-M25, F-M26 and F-M30. All are bottle-feeding
  paradigms, so one standard nipple serves for most; F-M26 needs a low-flow and a high-flow one, F-M25 a bottle whose
  pressure can be set, and Mizuno and Ueda's milk-only-while-sucking condition a valve that opens under suction. F-M24
  also runs on this rig, dry, with a finger in place of the nipple, so C covers 16 of the 20.
- **D. Nipple variants**: C, plus a breast analog, soft- and hard-walled bottles, and a vacuum-only teat. Adds F-M21,
  F-M22 and the breastfed half of F-M31, but not the oxygen saturation, which a robot has only if it is modeled from
  ventilation. F-M21 was funded by
  Playtex and F-M22 by Medela.
- **E. Tongue kinematics**: a breast analog, a jaw, and a way to sense the tongue's shape (a clear palate and a camera,
  embedded sensors, or an ultrasound phantom). Adds F-M23. The most expensive build, and the one that overlaps least with
  the others.

What this means for choosing findings:

- **C is the build-out to aim for.** It covers F-M2 and 14 other findings with one bottle setup, and F-M24 dry.
- **The airway is the cost that decides the scope** (open questions 1, 6 and 9). Without it (B) eight findings remain,
  and F-M2 is not among them.
- **F-M20 can be tested only in part.** Its first shift, after a week of feeding, fits P1; its second, between 6 and 12
  months, is put down to growth, which a fixed-size robot does not do.
- **F-M16 needs no new equipment, but its conclusion is a problem for the controllers rather than the rig**
  (open question 10).

## Open questions

1. Scope: sucking alone, or sucking, swallowing and breathing together (as in F-M2)?
2. Which parts of BabyBot's design to reproduce as-is, and which to adapt for Artie00.
3. The license on BabyBot's design, and on anything we reuse from it. So far (see [R2's notes](../robotics.md#r2-babybot)):
   the paper is CC BY 4.0, no patent turned up, and no design files are published, so rebuilding it from the paper looks
   free to do; files would have to be asked for.
4. What counts as success: matching BabyBot's results, or matching F-M2's infant data directly? (proposed by AI;
   confirm) Both, for different deliverables: matching BabyBot's published behaviors verifies the oral cavity (an
   engineering deliverable), and F-M2's infant data is what the research is judged against, through the claims in
   [Target outcomes](#outputs). Success for the research is a controller that is admissible and equivalent to the
   infants across development (Claims 0-2), and it is reported whatever the result.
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
9. Which of the [candidate findings](#outputs) does this project take on? Questions 1 and 6 decide which are possible:
   dry sucking alone leaves only [F-M24](../../requirements/research/motor.md#f-m24-non-nutritive-sucking-at-birth).
   See [Apparatus by finding](#apparatus-by-finding) for what each one needs built.
10. Is newborn feeding learned, or does it mature on its own? [F-M16](../../requirements/research/motor.md#f-m16-preterm-suck-rhythm-matures-with-age) and Bu'Lock et al. ([F-M17](../../requirements/research/motor.md#f-m17-swallowing-moves-to-the-end-of-inspiration)) say that preterm feeding
    follows postmenstrual age rather than experience. P1 plans controllers that improve with practice, and maps feeding
    experience to age ([time mapping](#time-mapping)), so this challenges the design. Reproducing the preterm course may need a
    mechanism of maturation as well. The shift after a term infant's first week of feeding ([F-M20](../../requirements/research/motor.md#f-m20-swallowing-and-breathing-over-the-first-year)) may fit practice better.
    The evidence is split: [F-M30](../../requirements/research/motor.md#f-m30-swallowing-pauses-shorten-with-gestation) also favors maturity over experience, while [F-M28](../../requirements/research/motor.md#f-m28-preterm-feeding-efficiency-and-experience) and [F-M29](../../requirements/research/motor.md#f-m29-feeding-experience-predicts-preterm-feeding) find that experience goes
    with better feeding. They measure different things (F-M16, F-M30 and Bu'Lock et al. rhythm and breathing, F-M28 and
    F-M29 how well infants feed), and all are observational. Hübl et al. (2020), in [F-M29](../../requirements/research/motor.md#f-m29-feeding-experience-predicts-preterm-feeding)'s notes,
    find the same split in one group of infants: experience went with how soon tube feeding ended, not with the sucking pattern.
11. Where in the breathing cycle does a mature swallow fall? The papers don't agree: the end of inspiration, from 35 weeks PMA
    ([F-M17](../../requirements/research/motor.md#f-m17-swallowing-moves-to-the-end-of-inspiration)) or only at term (Gewolb and Vice, 2006, who find the end of expiration commonest before that), expiration-swallow-expiration or inspiration-swallow-expiration (F-M2), or
    mid-expiration in the first 48 hours ([F-M20](../../requirements/research/motor.md#f-m20-swallowing-and-breathing-over-the-first-year)). They classify phases differently, at least in part: a pause is over 0.15 s without airflow in
    Bamford et al. (1992), and an apnea at least 2 s without chest movement in Gewolb and Vice. P1-BP1's O3 has to pick one scheme.
12. How closely must the tongue and oral cavity match the [newborn dimensions](../../requirements/research/motor.md#physiological-constraints) to be admissible?
    BabyBot's tongue (40 × 28 mm) is about average in width for a term fetus, but between the 90th and 95th centiles in length.

## Appendix 1: Verification methodologies

TODO: the verification methods for the engineering deliverables, in full detail.

### P1-BP1: Plausibility protocol for F-M2

**Status: Draft, not yet frozen.** This is the
[plausibility protocol](../research-process.md#the-process) for the research deliverable
*an analysis of control schemes for motor development*. It follows the research process's protocol
checklist, one section per item. It is frozen (tagged `protocol/P1-BP1` in ArtieExperiments) before
any data is collected for it. After that, controllers are tuned on the calibration experiments only,
and the test experiments are run once. Any later change is recorded as described in
[Amendments](#amendments).

Gewolb and Vice (2006) has now been read in full, and its statistics are under
[Primary outcomes](#primary-outcomes). The values that depend on them are still marked *TODO*. The protocol assumes open questions 1 and 6 are answered "sucking, swallowing
and breathing together" and "nutritive". With dry sucking alone, F-M2 cannot be tested, and this
protocol would shrink to the suck-rhythm findings the literature review adds.

| Checklist item | Section | State |
|---|---|---|
| System under study, boundary, substrate | [System, boundary, and substrate](#system-boundary-and-substrate) | Drafted. Substrate depends on open question 8 |
| Benchmark version and the calibration/test split | [Benchmark](#benchmark-newborn-feeding-v1) | Drafted. E-M?-1 needs its finding |
| Per experiment: primary outcomes, levels, measurement mapping, exclusion rules, deviations from the human paradigm | [Primary outcomes](#primary-outcomes), [Measurement mapping](#measurement-mapping), [Exclusion rules](#exclusion-rules), [Deviations from the infant paradigm](#deviations-from-the-infant-paradigm) | Drafted. Statistics and detection criteria are *TODO* |
| Δ per primary outcome, how it was chosen, raw or standardized | [Margins](#margins) | *TODO*: the statistics from Gewolb and Vice (2006) are now in, the margins are not chosen |
| α and multiplicity corrections | [α and multiplicity](#α-and-multiplicity) | Drafted |
| Individuals: what counts, how many, and why | [Individuals and sample size](#individuals-and-sample-size) | Drafted. Number is *TODO* |
| Time mapping | [Time mapping](#time-mapping) | Drafted |
| Constraint ledger | [Constraint ledger](#constraint-ledger) | Drafted. Two sources and a tolerance are *TODO* |
| Mechanisms: theory, free choices, free parameters with ranges | [Mechanisms compared](#mechanisms-compared) | *TODO*: controllers not yet designed |
| Null and ceiling per experiment | [Null and ceiling](#null-and-ceiling) | Drafted |
| Runs that fail for engineering reasons | [Failed runs](#failed-runs) | Drafted. Threshold is *TODO* |

#### System, boundary, and substrate

- **System under study:** how a newborn's oral motor control coordinates sucking, swallowing, and
  breathing during bottle feeding, and how that coordination matures with practice.
- **Inside the boundary** (what the controllers are responsible for): the timing and force of
  tongue and jaw movements, when to swallow, and how breathing is fitted around sucking and
  swallowing.
- **Outside the boundary** (held as close to the infant studies as practical, and listed in
  [Deviations from the infant paradigm](#deviations-from-the-infant-paradigm) where they aren't):
  the bottle and nipple, the fluid and its flow rate, the respiratory mechanics themselves (the
  robot's airway is a pump driven at the rate the controller asks for), and the swallow mechanics
  after the swallow is triggered.
- **Substrate:** the Artie00 oral cavity (*in robo*). Whether some individuals can be run in
  simulation (*in silico*) is open question 8, above. If they are, they are reported separately.

#### Benchmark (newborn-feeding v1)

Experiment IDs follow [ArtieExperiments](https://github.com/ArtieBots/ArtieExperiments/blob/main/docs/specifications/Experiments.md):
`E-M2-1` is the first experiment testing F-M2.

| Experiment | Source | Primary outcomes | Split |
|---|---|---|---|
| **E-M2-1** - earliest feeding | [F-M2](../../requirements/research/motor.md#f-m2-breathing-sucking-and-swallowing): Vice and Gewolb, 32-33.9 weeks postmenstrual age (PMA) | O1, O2, O3 | Calibration |
| **E-M2-2** - mature term feeding | Bamford et al. (1992), term neonates | O2, O3 | Calibration |
| **E-M2-3** - maturation | F-M2: Vice and Gewolb, 34-35.9 and ≥36 weeks PMA | O1, O2, O3, as a trajectory across the bands | Test |
| **E-M?-1** - fluid (candidate) | Mizuno et al. (2002): breast milk, formula and water in term neonates | O3 under each fluid, and breathing rate | Test, once it is added as a finding (which gives it its ID) |

The split puts the two ends of development in calibration, and the course between them in test.
A controller may be tuned so that it starts immature (E-M2-1) and ends mature (E-M2-2), and the time
mapping may be fitted to those two points. It must then produce the course in between (E-M2-3), and
the way coordination responds to a change of fluid it was never trained on (E-M?-1), without further
tuning. E-M2-1 and E-M2-3 come from the same infants, so E-M2-3 tests generalization across
development, not across studies. E-M?-1 is the independent test, and adding it as a finding is part
of the literature review.

**Other experiments this benchmark could use** (proposed by AI; confirm), now that they are findings:

- [F-M15](../../requirements/research/motor.md#f-m15-suck-and-swallow-rhythm-in-the-first-month) (Qureshi et al.) could replace or join E-M2-2 as the term end of the course: it reports standard
  deviations, and follows the same infants for a month.
- [F-M17](../../requirements/research/motor.md#f-m17-swallowing-moves-to-the-end-of-inspiration) (Mizuno and Ueda) covers almost the same ages as E-M2-3 in different infants, so it would test
  generalization across *studies*, which E-M2-3 can't.
- [F-M21](../../requirements/research/motor.md#f-m21-breastfeeding-compared-with-bottle-feeding) (Goldfield et al.) varies the bottle, as E-M?-1 varies the fluid.

**The infants behind E-M2-1 and E-M2-3** (from Vice and Gewolb's full text): 34 preterm infants (18
boys) born at 26-33 weeks' gestation (mean 28.4) weighing 718-1590 g (mean 1065 g), each studied
weekly on two or more occasions from 1-5 days after oral feeding began (usually at 32-34 weeks PMA)
until discharge, between 32.1 and 39.6 weeks PMA. Every feed was a normally scheduled bottle feed of
the infant's usual breast milk or preterm formula - nutritive sucking, which is why the protocol
assumes "nutritive" for open question 6.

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
Gewolb and Vice (2006), which this protocol should take its O1-O3 statistics from. From its full text, its measures are
close to these but not the same:

- For **O1**, it reports the percentage of *swallows* that are apneic (16.6%, 6.6% and 1.5%, falling with age), not of
  feeds that show the pattern. O1 could be redefined to match.
- For **O2**, it reports the variability of breath-breath and swallow-breath intervals, rather than a circular variance.
- Its age bands are 35 weeks PMA or less, over 35 weeks, and term, where E-M2-1 and E-M2-3 use 32-33.9, 34-35.9 and
  36 or more.
- Its 20 preterm infants are those of Gewolb et al. (2001), and its 16 term infants those of Qureshi et al. (2002). The
  preterm infants may also overlap with Vice and Gewolb's 34: same group, same range of gestational ages.
- For **O3**, it classifies each swallow by the breathing before and after it, from chest movement, with an apnea being at
  least 2 s.

Its statistics are means, with standard errors (not standard deviations) in parentheses. The preterm columns are 21 and 20
recordings of the same 20 infants, each treated as a separate data point.

| Gewolb and Vice (2006) | Preterm, ≤35 weeks PMA | Preterm, >35 weeks PMA | Term, 1-4 days | Term, 1 month | Term, combined |
|---|---|---|---|---|---|
| Apneic swallows, % (O1) | 16.6 (4.7) | 6.6 (1.6)* | - | - | 1.5 (0.4) |
| Breath-breath coefficient of variation (O2) | 0.693 (0.059) | 0.641 (0.052) | - | - | 0.405 (0.016) |
| Swallow-breath coefficient of variation (O2) | 0.259 (0.021) | 0.260 (0.021) | - | - | 0.342 (0.021) |
| Inspiration-swallow-inspiration, % (O3) | 6.6 (1.1) | 10.6 (1.7) | 11.4 (1.0) | 7.8 (1.4) | 9.5 (0.9) |
| Inspiration-swallow-apnea, % (O3) | 0.2 (0.1) | 0.2 (0.1) | 0.0 (0.0) | 0.0 (0.0) | 0.0 (0.0) |
| Inspiration-swallow-expiration, % (O3) | 12.3 (2.5) | 15.1 (3.2) | 38.6 (3.1) | 45.3 (4.0) | 42.0 (2.6) |
| Apnea-swallow-inspiration, % (O3) | 6.5 (0.9) | 3.7 (0.6) | 0.3 (0.1) | 0.7 (0.3) | 0.5 (0.2) |
| Apnea-swallow-apnea, % (O3) | 15.8 (4.0) | 5.6 (1.5) | 0.6 (0.4) | 1.5 (0.5) | 1.0 (0.3) |
| Apnea-swallow-expiration, % (O3) | 0.5 (0.2) | 0.5 (0.2) | 0.1 (0.1) | 0.5 (0.3) | 0.3 (0.2) |
| Expiration-swallow-inspiration, % (O3) | 33.4 (4.0) | 37.3 (4.1) | 31.7 (4.4) | 28.7 (4.5) | 30.1 (3.1) |
| Expiration-swallow-apnea, % (O3) | 6.7 (0.9) | 4.0 (0.6) | 0.3 (0.2) | 1.1 (0.3) | 0.7 (0.2) |
| Expiration-swallow-expiration, % (O3) | 17.9 (3.4) | 22.7 (3.5) | 17.3 (2.2) | 17.2 (2.0) | 17.3 (1.5) |

\* From the abstract. The results section gives 6.7 (1.8).

Two of these bear on the outcomes below. The swallow-breath interval is *more* variable at term, which the authors did not
expect, so O2's "stabilizes with age" depends on the measure chosen. And the commonest preterm relationship is
expiration-swallow-inspiration, not the two that Vice and Gewolb (2008) name.


| ID | Outcome | [Level](../research-glossary.md#observables-and-level-of-abstraction) | Measured from | Developmental claim it tests |
|---|---|---|---|---|
| **O1** | Proportion of feeds showing *alternating blocks* of suck-swallow and breathing | B | Swallow and breath event timing | Seen only in the earliest studies (32-33 weeks PMA), then disappears |
| **O2** | Stability of the phase of swallows within the breathing cycle (for example, the circular variance of swallow phase within each feed) | P | Pharyngeal pressure and airflow | Stabilizes with age |
| **O3** | The distribution of swallow:breath ratios, and of where in the breathing cycle swallows fall (for example, the proportion of swallows followed by inspiration) | P | Pharyngeal pressure and airflow | Matures with age; depends on the fluid (E-M?-1) |

Because these are about change over time, each is analyzed as a
[developmental trajectory](../research-outcomes.md#developmental-trajectories): its value at each
age band, and the parameters of a mixed-effects model across the bands (see [Analysis](#analysis)).

#### Measurement mapping

Pharyngeal pressure → the robot's pharyngeal pressure sensor; nasal airflow → airflow at the robot's
airway; thoraco-abdominal movement → the airway pump's displacement. Swallows and breaths are
detected from the robot's signals with the papers' criteria. The infant recordings used a transnasal
pharyngeal pressure catheter, a nasal thermistor and a thoracic strain gauge. The group's published criteria are:

- **Run:** three or more sucks or swallows, no more than 2 s apart (Gewolb et al., 2001; Qureshi et al., 2002).
- **Breath:** a movement at least 20% of the amplitude of the latest uninterrupted breaths, with peaks marked by hand
  (Bamford et al., 1992).
- **Swallow:** a peak in pharyngeal pressure. No threshold found in these papers (*TODO*: choose one).

No mapping parameter is fitted to the infant
data, so the mapping adds no free parameters.

#### Exclusion rules

Feeds are excluded only by the infant papers' own exclusion rules. Vice and Gewolb state none for
feeds, only eligibility criteria for infants: older than 32 weeks PMA when studied and 24 weeks
gestational age at birth, bottle-fed for about half their oral feeds, and no intraventricular
hemorrhage above grade 2, concurrent sepsis, craniofacial anomalies or maternal drug abuse. These have
no robot equivalent beyond "a healthy, working individual" (see [Failed runs](#failed-runs)).
Bamford et al. (1992) never used an infant's first feed, and left breath intervals over 2 s out of the
breathing rate. Gewolb and Vice (2006) state no exclusions for feeds, but stopped any
that reached 20 minutes, and left out swallow-breath intervals under 0.1 s.

#### Deviations from the infant paradigm

- **Breathing** is a pump driven at the rate the controller asks for, not lungs, so respiratory
  mechanics are outside the boundary. Vice and Gewolb also report narial–thoracic synchronization
  (the proportion of breaths in which nasal airflow and chest movement coincide), which rises with
  age. That is a property of respiratory mechanics, so it is listed in the plausibility profile as
  *not runnable*, not as a failure.
- **Swallowing** after the trigger is mechanical, not modeled.
- **Sensors** stand in for the infant instruments, as in the [measurement mapping](#measurement-mapping).
- *TODO*: the bottle, nipple and fluid used, once open question 6 and the mechanical design settle
  them, against the infant studies'.

#### Margins

*TODO*, from the statistics of Gewolb and Vice (2006), [above](#primary-outcomes), and Bamford et al. (1992):
Vice and Gewolb (2008) reports O1-O3 only qualitatively, so it cannot supply margins on its own. Δ for
each outcome comes from the [usual order](../research-outcomes.md#choosing-the-margin-δ).
Between-study variation is possible for O2 and O3 at term, since Bamford et al., Mizuno et al. and
Qureshi et al. (1999) all measure term swallow–breath coordination. Otherwise Δ is the
small-telescopes margin, from Vice and Gewolb's 34 infants.

All three margins are raw (proposed by AI; confirm), since the robot's measures are computed the
same way as the infants' and share their units: O1 is a difference in proportions, O2 a difference
in circular variance (unitless), and O3 a difference in proportions (for example, of swallows
followed by inspiration).

#### α and multiplicity

- **α = 0.05** for every equivalence test (two one-sided Welch *t*-tests; for O1, the equivalent
  test on a difference in proportions).
- **"Equivalent across development"** means equivalent on every primary outcome at every E-M2-3
  band. It is an [intersection–union claim](../research-outcomes.md#many-outcomes-and-many-experiments),
  so it needs no multiplicity correction.
- **Reports of which outcomes or bands passed** use Holm's correction across everything reported.

#### Individuals and sample size

- **Individual:** one complete developmental run of one controller, from its declared immature
  initial state through to the end of E-M2-3, with its own seed and its own draw of the parameters
  that stand for individual differences. The learned state is reset between individuals. Repeated
  feeds within a run are repeated measures of that individual, analyzed the way Vice and Gewolb
  analyze weekly recordings of the same infant.
- **Hardware:** every run records the tongue part used, and each part's cycle count, so that
  wear and part-to-part differences can be checked as covariates.
- **How many:** an equivalence power analysis for each primary outcome, from the infants'
  standard deviations and Δ, aiming at 80% power (*TODO*: needs the standard deviations from Gewolb and
  Vice, 2006). With only a few robot individuals, the
  [single-case fallback](../research-outcomes.md#when-there-are-only-a-few-robot-individuals)
  supports "within the infant range" and nothing more.
- **Fixed sample.** The number of individuals is set here. Results are not looked at until every
  individual has run, so the decision to stop can't depend on how the results look.

#### Time mapping

Robot development is indexed by cumulative feeding experience (feeds completed). It is mapped to
PMA by a monotonic function with two parameters, fitted so that the robot's start matches E-M2-1's
age band and its end matches term (E-M2-2). Those two parameters are free parameters, fitted on
calibration experiments only. E-M2-3's age bands are then read off the mapping.

#### Constraint ledger

| Constraint | Kind | Source |
|---|---|---|
| The controller uses only signals an infant can sense: oral touch and pressure, fluid in the mouth and pharynx, its own movements, and respiratory sensation. It has no access to the experiment's measurements or to a "coordination score". | Hard | Boundary statement |
| The learning signal is one an infant could have: for example, fluid intake, satiation, and sensory consequences such as coughing or choking. Not an error computed by the experimenter. | Hard | Boundary statement |
| The total feeding experience a controller gets to reach maturity is no more than infants get over the same span of PMA (feeds per day × days). | Hard | *TODO*: feeding frequency from the literature review |
| Sensorimotor delays are no shorter than the infant's. | Hard | *TODO*: from the literature review |
| The tongue and oral cavity are within the dimensions of a newborn's. | Hard | [Physiological constraints](../../requirements/research/motor.md#physiological-constraints). *TODO*: how close is close enough (open question 12) |
| Brainstem pattern generators for sucking, swallowing and breathing exist. A controller with nothing playing that role is reported as a soft violation. This bears on T-M2, which denies a central motor program, so it is discussed before the protocol is frozen. | Soft | Barlow (2009) (`barlow-cpg`), and Robotics references, physiology overview 2 (*Suckling, Feeding, and Swallowing*): *TODO*, check |

#### Mechanisms compared

| Mechanism | Theory | Free choices | Free parameters (with ranges) |
|---|---|---|---|
| **DST controller** | [T-M2](../theories.md#t-m2-dynamic-systems-theory) | *TODO*, when designed (for example, the form of the dynamic field and its coupling to the tongue's mechanics) | *TODO* (for example, the field's time constants and coupling strengths), plus the two time-mapping parameters |
| **NGST controller** | [T-M3](../theories.md#t-m3-neuronal-group-selection-theory) | *TODO* (for example, how the initial repertoire is represented, and the selection rule) | *TODO* (for example, the repertoire's initial variability and the selection rate), plus the two time-mapping parameters |
| **RSP controller** | [T-M4](../theories.md#t-m4-reinforcement-from-sensorimotor-predictability) | *TODO* (for example, the predictor, and how prediction accuracy becomes reward) | *TODO* (for example, the predictor's learning rate), plus the two time-mapping parameters |

Every free parameter is tuned on calibration experiments only, and its range is declared here
before tuning. [Robustness](../research-outcomes.md#robustness-to-tuning) (the fraction of that range
for which Claims 1 and 2 still hold on E-M2-1 and E-M2-2) is reported for each controller.

#### Null and ceiling

These are the two reference points of the
[normalized score](../research-outcomes.md#a-normalized-score-per-experiment) for each test
experiment.

- **Null: no development.** The controller frozen at its E-M2-1 state. It is the null for E-M2-3:
  no maturation at all.
- **Null: fixed mature.** A hand-tuned mature pattern from the start, with no immaturity. It is not a
  score reference point, but it is reported alongside the controllers, to show what fitting E-M2-2
  without development looks like.
- **Ceiling:** for E-M2-3, the sampling distribution of Vice and Gewolb's own statistics (an
  optimistic ceiling, since there is no replication of their preterm data). For E-M?-1, the same for
  Mizuno et al.'s.

#### Failed runs

A run interrupted by a hardware failure (a torn tongue, a crashed driver) resumes from its saved
learned state on a replacement part, and the replacement is recorded. A run that loses more than
*TODO* feeds to failures is excluded and re-run from scratch. Every exclusion is reported.

#### Analysis

Per controller, the claims in [Research Outcomes](../research-outcomes.md#findings-results-and-biological-plausibility):

- **[Claim 0](../research-outcomes.md#claim-0-admissible):** each controller's design checked
  against the [constraint ledger](#constraint-ledger) before it runs. An inadmissible controller is
  still run and reported, but not compared.
- **[Claim 1](../research-outcomes.md#claim-1-reproduces):** each primary outcome changes across the
  E-M2-3 bands in the direction the infants' does, by the infant papers' test.
- **[Claim 2](../research-outcomes.md#claim-2-equivalent):** Welch TOST for each primary outcome at
  each age band of E-M2-3 (and each fluid of E-M?-1). O1-O3 are also fitted with a mixed-effects model
  across bands, as the infants' data is, and its parameters get equivalence tests.
- **[Claim 3](../research-outcomes.md#claim-3-generalizes):** Claims 1 and 2 hold on E-M2-3 and
  E-M?-1, which no free parameter was tuned on.
- **[Claim 4](../research-outcomes.md#claim-4-more-plausible-than):** Δelpd and SE between each pair
  of admissible controllers on E-M2-3 and E-M?-1, and the normalized score *s<sub>e</sub>* for each.
  With so few test experiments, the comparison is reported but treated as weak unless the difference
  is large.

Results are reported as each controller's
[plausibility profile](../research-process.md#reporting-the-plausibility-profile), with its claims
worded as in [Research Outcomes](../research-outcomes.md), and published as a result bundle from
ArtieExperiments.

#### Amendments

Once the protocol is frozen, any change is committed with the reason and reported with the results,
as the [research process](../research-process.md#the-process) requires. In ArtieExperiments a frozen
protocol is never edited, so a change there is a new protocol, `P1-BP2`, which says what changed
from P1-BP1 and why.

#### References for this protocol

- Bamford, O., Taciak, V., & Gewolb, I. H. (1992). The relationship between rhythmic swallowing and breathing during suckle feeding in term neonates. *Pediatric Research*. DOI [10.1203/00006450-199206000-00016](https://doi.org/10.1203/00006450-199206000-00016) (`bamford-swallowing`)
- Barlow, S. M. (2009). Central pattern generation involved in oral and respiratory control for feeding in the term infant. *Current Opinion in Otolaryngology & Head and Neck Surgery*, 17, 187-193. DOI [10.1097/MOO.0b013e32832b312a](https://doi.org/10.1097/MOO.0b013e32832b312a) (`barlow-cpg`)
- Gewolb, I. H., Vice, F. L., Schweitzer-Kenney, E. L., Taciak, V. L., & Bosma, J. F. (2001). Developmental patterns of rhythmic suck and swallow in preterm infants. *Developmental Medicine & Child Neurology*, 43, 22-27. DOI [10.1111/j.1469-8749.2001.tb00381.x](https://doi.org/10.1111/j.1469-8749.2001.tb00381.x) - the recording methods Vice and Gewolb cite (`gewolb-rhythmic`)
- Gewolb, I. H., & Vice, F. L. (2006). Maturational changes in the rhythms, patterning, and coordination of respiration and swallow during feeding in preterm and term infants. *Developmental Medicine & Child Neurology*, 48, 589-594. DOI [10.1017/S001216220600123X](https://doi.org/10.1017/S001216220600123X) - the quantitative source for O1-O3 (`gewolb-maturational`)
- Mizuno, K., Ueda, A., & Takeuchi, T. (2002). Effects of different fluids on the relationship between swallowing and breathing during nutritive sucking in neonates. *Biology of the Neonate*. DOI [10.1159/000047183](https://doi.org/10.1159/000047183) (`mizuno-fluids`)
- Qureshi, M., et al. (1999). Changes in rhythmic swallow patterns and swallow-breath interactions during suckle feeding in term infants during the first month of life. *Pediatric Research* (abstract). DOI [10.1203/00006450-199904020-01304](https://doi.org/10.1203/00006450-199904020-01304) (`qureshi-swallow`)
- Qureshi, M. A., Vice, F. L., Taciak, V. L., Bosma, J. F., & Gewolb, I. H. (2002). Changes in rhythmic suckle feeding patterns in term infants in the first month of life. *Developmental Medicine & Child Neurology*, 44, 34-39. DOI [10.1111/j.1469-8749.2002.tb00256.x](https://doi.org/10.1111/j.1469-8749.2002.tb00256.x) (`qureshi-suckle`)
- Vice, F. L., & Gewolb, I. H. (2008). Respiratory patterns and strategies during feeding in preterm infants. *Developmental Medicine & Child Neurology*. DOI [10.1111/j.1469-8749.2008.02065.x](https://doi.org/10.1111/j.1469-8749.2008.02065.x) (`vice-respiratory`)

## Appendix 2: Implementation details

TODO: this section serves as a scratch space for proposing implementation details and narrowing them down until we are left with a solid plan for accomplishing the project.

[Projects](./README.md) | [Research plan](../README.md)
