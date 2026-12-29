# Theories of Development

[Research plan](./README.md)

Theories of human development that try to explain the [findings](../requirements/research/README.md).
In some cases, papers here provide evidence for or against other theories, rather than describing
theories in their own right.

Each entry lists the findings it bears on (**Explains**) once that has been worked out.

**TODO**: confirm the proposed Explains links below - each was proposed from the theory's claims and the findings' content, and still needs checking against the papers.

| ID | Theory | Modality |
|---|---|---|
| [T-A1](#t-a1-auditory-perceptual-objects-as-generative-models) | Auditory segmentation via generative models | Auditory |
| [T-A2](#t-a2-self-supervised-learning-of-speech-units-through-vocal-imitation) | Self-supervised acquisition of phonology | Auditory |
| [T-V1](#t-v1-two-process-theory-of-face-processing) | Two-process theory of face processing | Visual |
| [T-M1](#t-m1-factors-in-gross-motor-development) | Factors in gross motor development (meta-analysis) | Motor |
| [T-M2](#t-m2-dynamic-systems-theory) | Dynamic Systems Theory | Motor (and cognitive) |
| [T-M3](#t-m3-neuronal-group-selection-theory) | Neuronal Group Selection Theory | Motor |
| [T-M4](#t-m4-reinforcement-from-sensorimotor-predictability) | Reinforcement from Sensorimotor Predictability | Motor |
| [Comparison](#comparing-dst-ngst-and-rsp) | DST, NGST and RSP side by side | Motor |
| [T-I](#intrinsic-motivation) | Intrinsic motivation | Cross-cutting |

## Auditory

### T-A1: Auditory perceptual objects as generative models

- **Theory:** This is a theory of how auditory segmentation is done.
- **Source:** Winkler and Schröger, *Auditory perceptual objects as generative models: Setting the stage for communication by sound*. DOI [10.1016/j.bandl.2015.05.003](https://doi.org/10.1016/j.bandl.2015.05.003) (`winkler-perceptual`)
- **Explains:** *(proposed; confirm)* [F-A2](../requirements/research/auditory.md#f-a2-speech-vs-non-speech) - telling speech from non-speech treats them as different auditory objects; [F-A7](../requirements/research/auditory.md#f-a7-memory-for-speech-sounds) - habituation to a sound, and recovery from it, fits a generative model whose predictions improve; [F-A1](../requirements/research/auditory.md#f-a1-sound-localization) - localization is one of the cues that segment a scene into sound sources.
- **Notes:** -

### T-A2: Self-supervised learning of speech units through vocal imitation

- **Theory:** Theory of how infants acquire their primary language’s phonology via self-supervised learning.
- **Source:** Georges et al., *Decode, Move and Speak! Self-supervised Learning of Speech Units, Gestures, and Sound Relationships Using Vocal Imitation*. DOI [10.1162/coli_a_00532](https://doi.org/10.1162/coli_a_00532) (`georges-decode`)
- **Explains:** *(proposed; confirm)* [F-A4](../requirements/research/auditory.md#f-a4-native-language-preference) - a preference for the native language implies learning from prenatal exposure; [F-A5](../requirements/research/auditory.md#f-a5-native-language-utterances) - as F-A4; [F-A6](../requirements/research/auditory.md#f-a6-language-discrimination-by-rhythm) - rhythm classes are what self-supervised learning of speech would pick up first.
- **Notes:**

## Visual

### T-V1: Two-process theory of face processing

- **Theory:** Theory of how infants process faces.
- **Source:** Johnson et al., *The two-process theory of face processing: Modifications based on two decades of data from infants and adults*. DOI [10.1016/j.neubiorev.2014.10.009](https://doi.org/10.1016/j.neubiorev.2014.10.009) (`johnson-twoprocess`)
- **Explains:** *(proposed by AI; confirm)* [F-V1](../requirements/research/visual.md#f-v1-face-like-stimuli-before-birth) - a preference for face-like configurations before birth: the subcortical 'Conspec' process; [F-V10](../requirements/research/visual.md#f-v10-decline-of-face-tracking) - face tracking declining in the second month is the classic evidence for Conspec handing over to cortical learning; [F-V5](../requirements/research/visual.md#f-v5-eye-contact) - the eye-contact preference is attributed to the same early bias; [F-V7](../requirements/research/visual.md#f-v7-novel-faces) - preferring a new face over a known one involves the learning ('Conlern') process; [F-V11](../requirements/research/visual.md#f-v11-preference-for-female-faces) - a preference that follows the primary caregiver's sex is learned (Conlern); [F-A8](../requirements/research/auditory.md#f-a8-mothers-voice-and-face) - mother's-face preference built through her voice is face learning across modalities.
- **Notes:** -

## Motor

### T-M1: Factors in gross motor development

- **Theory:** Meta-analysis of gross motor skill development studies, showing the following: Strong effect on GMD: Low birthweight. Moderate effect: Over weight; Shorter gestational age; Sleeping on back
- **Source:** Boonzaaijer et al., *Factors associated with gross motor development from birth to independent walking: A systematic review of longitudinal research*. DOI [10.1111/cch.12830](https://doi.org/10.1111/cch.12830) (`boonzaaijer-gross`)
- **Explains:** *(proposed by AI; confirm)* [F-M12](../requirements/research/motor.md#f-m12-sitting-across-cultures) - sitting proficiency varying with culture and opportunity is the kind of factor the review weighs; [F-M13](../requirements/research/motor.md#f-m13-gross-motor-milestones) - the milestone time course it explains (an overview paper).
- **Notes:** -

### T-M2: Dynamic Systems Theory

- **Theory:** Dynamic Systems Theory of motor development
- **Source:** Spencer et al., *Twenty Years and Going Strong: A Dynamic Systems Revolution in Motor and Cognitive Development*. DOI [10.1111/j.1750-8606.2011.00194.x](https://doi.org/10.1111/j.1750-8606.2011.00194.x) (`spencer-dynamic`)
- **Explains:** *(proposed; confirm)* [F-M10](../requirements/research/motor.md#f-m10-newborn-stepping) - the stepping reflex disappearing and reappearing is a classic dynamic systems case (Thelen), explained by the body changing rather than a lost program; [F-M2](../requirements/research/motor.md#f-m2-breathing-sucking-and-swallowing) - coordination emerging from interacting suck, swallow and breathing rhythms ('islands of stability'); [F-M8](../requirements/research/motor.md#f-m8-motor-planning-before-and-after-birth) - a U-shaped course: motor planning present before birth, lost, then regained; [F-M12](../requirements/research/motor.md#f-m12-sitting-across-cultures) - context and opportunity shaping when sitting emerges.
- **Notes:** Additional paper for this theory: Smith and Thelen, *Development as a dynamic system*, Trends in Cognitive Sciences (2003), DOI [10.1016/S1364-6613(03)00156-6](https://doi.org/10.1016/S1364-6613(03)00156-6) (`dst-tics-2003`). Also, here’s a paper about using DST to create a model of infant habituation/dishabituation results: [Using dynamic field theory to rethink infant habituation - PubMed](https://pubmed.ncbi.nlm.nih.gov/16637762/). And here is DFT: Erlhagen and Schöner, *Dynamic field theory of movement preparation*, Psychological Review (2002), DOI [10.1037/0033-295X.109.3.545](https://doi.org/10.1037/0033-295X.109.3.545) (`erlhagen-dft`). Further papers, by what they are for:
    - *Background:* Spencer et al., *Contributions of dynamic systems theory to cognitive development*, Cognitive Development (2012), DOI [10.1016/j.cogdev.2012.07.006](https://doi.org/10.1016/j.cogdev.2012.07.006) (`spencer-contributions`).
    - *From dynamics to cognition:* Samuelson et al., *Grounding Cognitive-Level Processes in Behavior: The View From Dynamic Systems Theory*, Topics in Cognitive Science (2015), DOI [10.1111/tops.12129](https://doi.org/10.1111/tops.12129) (`samuelson-grounding`).
    - *Building it on a robot:* Lomp et al., *Developing Dynamic Field Theory Architectures for Embodied Cognitive Systems with cedar*, Frontiers in Neurorobotics (2016), DOI [10.3389/fnbot.2016.00014](https://doi.org/10.3389/fnbot.2016.00014) (`lomp-architectures`). A software framework for dynamic field theory, so a place to start for P1's DST controller. Open access.
    - *DST applied to infant feeding:* Goldfield, *A Dynamical Systems Approach to Infant Oral Feeding and Dysphagia: From Model System to Therapeutic Medical Device*, Ecological Psychology (2007), DOI [10.1080/10407410709336949](https://doi.org/10.1080/10407410709336949) (`goldfield-dysphagia`, not yet read), and Goldfield et al., *Neonatal Feeding Behavior as a Complex Dynamical System*, Seminars in Speech and Language (2017), DOI [10.1055/s-0037-1599105](https://doi.org/10.1055/s-0037-1599105) (`goldfield-neonatal`). The second is written for clinicians: it frames feeding as a dynamical system, so check whether it offers a mechanism. *(From the abstract; check against the full text.)*

### T-M3: Neuronal Group Selection Theory

- **Theory:** Neuronal Group Selection Theory of motor development
- **Source:** Hadders-Algra, *The Neuronal Group Selection Theory: a framework to explain variation in normal motor development*, Developmental Medicine & Child Neurology (2000). DOI [10.1111/j.1469-8749.2000.tb00714.x](https://doi.org/10.1111/j.1469-8749.2000.tb00714.x) (`haddersalgra-ngst`)
- **Explains:** *(proposed; confirm)* [F-M1](../requirements/research/motor.md#f-m1-fetal-general-movements) - the onset of general movements is the 'primary variability' the theory starts from; [F-M9](../requirements/research/motor.md#f-m9-sitting-posture-under-perturbation) - a variable repertoire of direction-specific postural adjustments at 1 month, from the theory's own research group; [F-M4](../requirements/research/motor.md#f-m4-general-movements-after-birth) - the variation and quality of general movements (an overview paper).
- **Notes:** This is an alternative to the dynamic systems theory of motor development. Further reading by the same author on this theory: *Variation and Variability: Key Words in Human Motor Development*, DOI [10.2522/ptj.20100006](https://doi.org/10.2522/ptj.20100006) (`haddersalgra-variation`). The theory it grew from is Edelman, *Neural Darwinism: Selection and reentrant signaling in higher brain function*, Neuron (1993), DOI [10.1016/0896-6273(93)90304-a](https://doi.org/10.1016/0896-6273(93)90304-a) (`edelman-darwinism`). Background on movement, and the theories of it: Hadders-Algra, *Early human motor development: From variation to the ability to vary and adapt* (2018), DOI [10.1016/j.neubiorev.2018.05.009](https://doi.org/10.1016/j.neubiorev.2018.05.009) (`haddersalgra-early`).

### T-M4: Reinforcement from Sensorimotor Predictability

- **Theory:** Reinforcement from Sensorimotor Predictability (RSP)
- **Source:** Ravid-Roth et al., *Learning to move, moving to learn: A quarter century of insights into infant motor development*. DOI [10.1016/j.infbeh.2025.102131](https://doi.org/10.1016/j.infbeh.2025.102131) (`ravidroth-learning`)
- **Explains:** *(proposed; confirm)* [F-M5](../requirements/research/motor.md#f-m5-arm-into-a-beam-of-light) - keeping the hand in the light makes the arm's visual consequences predictable; [F-V2](../requirements/research/visual.md#f-v2-body-perception) - sensitivity to the synchrony between seen and felt stroking of one's own face; [F-A3](../requirements/research/auditory.md#f-a3-mothers-voice) - sucking patterns learned because they predictably produce the mother's voice; [F-M14](../requirements/research/motor.md#f-m14-visual-feedback-in-reaching) - using visual feedback to steer reaching.
- **Notes:** Open access. This is the paper that proposes RSP as a theory of *infant* motor development: it reviews the field, then extends to infants a mechanism first proposed for adults. *(From the full text.)* Further papers, by what they are for:
    - *The adult work it comes from:* Hemed et al., *Motivation(s) from control: response-effect contingency and confirmation of sensorimotor predictions reinforce different levels of selection*, Experimental Brain Research (2022), DOI [10.1007/s00221-022-06345-3](https://doi.org/10.1007/s00221-022-06345-3) (`hemed-motivation`), and Karsh, *How agency shapes behavior and performance: the triple impact of control-feedback on stimulus-response learning, motor reinforcement, and motivated action selection*, Frontiers in Psychology (2026), DOI [10.3389/fpsyg.2026.1730025](https://doi.org/10.3389/fpsyg.2026.1730025) (`karsh-agency`, open access), in which adults press keys.
    - *A model of it:* Spisak et al., *A Computational Model of Infant Sensorimotor Exploration in the Mobile Paradigm*, IEEE Transactions on Cognitive and Developmental Systems (2026), DOI [10.1109/tcds.2025.3635281](https://doi.org/10.1109/tcds.2025.3635281) (`spisak-mobile`, open access). It reproduces infants' behavior when a limb is tied to a mobile. Ravid-Roth et al. cite it in support of RSP, but it doesn't use the term itself. Its infant data comes from other studies, so those would be the [findings](../requirements/research/README.md) rather than this. The nearest thing here to a ready-made RSP controller.

### Comparing DST, NGST and RSP

*(Proposed by AI; confirm against the papers.)* A side-by-side reading of the three theories P1 compares, from the
sources above. It is a starting point for discussion, not a settled account.

| | **DST** ([T-M2](#t-m2-dynamic-systems-theory)) | **NGST** ([T-M3](#t-m3-neuronal-group-selection-theory)) | **RSP** ([T-M4](#t-m4-reinforcement-from-sensorimotor-predictability)) |
|---|---|---|---|
| **Key sources** | Thelen and Smith; Spencer et al. (2011) | Edelman (1993); Hadders-Algra (2000, 2018) | Ravid-Roth et al. (2025), from Eitam, Karsh and Hemed's adult work |
| **Core claim** | Movement self-organizes from the interaction of body, nervous system, task and environment. No part, including the brain, holds the plan. | The brain starts with a large inborn repertoire of neural circuits. Experience selects the ones that work. | Actions are reinforced when their sensory consequences are predictable. No external reward is needed. |
| **Where new behavior comes from** | Stable patterns (*attractors*) of the whole body-environment system. Change happens when a *control parameter* (such as body weight or flow rate) pushes the system to a new stable state. | Two phases. First, *primary variability*: varied but not yet adapted to the environment. Then selection, based on sensory feedback, gives *secondary variability*: adapted, flexible variation. | Spontaneous movement, made more likely when what the infant predicted matches what it then senses. |
| **Role of variability** | A sign of instability before a transition, and the raw material for exploration | The core of the theory. Too little variability (stereotyped movement) is a sign of brain damage. | Needed for exploration (motor noise), but not central |
| **Role of the brain** | One component among many, with no privileged program | Central. Development is change in which neural circuits are used. | It predicts sensory outcomes (forward models) and compares them with what happens |
| **Learning signal** | None as such: the system settles into stable states | Sensory feedback, judged by "value systems" (left vague) | How well predicted and actual sensory feedback match |
| **Maturation versus experience** | Both: the body changing is itself a control parameter | Both: the repertoire matures with age, and selection needs experience | Mostly experience |
| **Usual formalism** | Coupled oscillators, dynamic field theory (Erlhagen and Schöner; Lomp et al.'s software) | No standard one (Edelman's "Darwin" robots are the nearest) | A predictor plus reinforcement learning (Spisak et al.'s model) |
| **Evidence base** | Large: decades of infant work (stepping, reaching, the A-not-B error) | Large in motor assessment, especially general movements | Small: mostly adults pressing keys. The infant version dates from 2025. |
| **Main weakness** | Hard to falsify, since almost any pattern can be called an attractor | The selection mechanism is underspecified | Doesn't say where the first movements come from, and has little infant evidence so far |

For [P1: Oral cavity](./projects/P1-oral-cavity.md), whose controllers the comparison is for:

| | **DST** | **NGST** | **RSP** |
|---|---|---|---|
| **How it describes feeding** | Sucking, swallowing and breathing as coupled rhythms that lock into stable phase relations. Vice and Gewolb's "islands of stability" ([F-M2](../requirements/research/motor.md#f-m2-breathing-sucking-and-swallowing)) are this theory's language; Goldfield applies it directly. | An inborn repertoire of suck and swallow patterns, narrowed by feedback from milk flow, choking or coughing | Sucks are reinforced when they reliably produce milk flow and pressure that can be predicted |
| **Fits best** | [F-M21](../requirements/research/motor.md#f-m21-breastfeeding-compared-with-bottle-feeding) and [F-M22](../requirements/research/motor.md#f-m22-nutritive-and-non-nutritive-sucking): the bottle or the milk flow changes the coordination, so the environment is part of the system | [F-M16](../requirements/research/motor.md#f-m16-preterm-suck-rhythm-matures-with-age) and Bu'Lock et al.: maturation follows age, not practice, which fits an inborn repertoire maturing | [F-A3](../requirements/research/auditory.md#f-a3-mothers-voice): infants learn to suck in the pattern that plays their mother's voice |
| **Trouble with** | [P1-BP1](./projects/P1-oral-cavity.md#constraint-ledger)'s constraint that brainstem pattern generators exist, since DST denies a central motor program | Turning "selection" into a controller without inventing the details | [F-M16](../requirements/research/motor.md#f-m16-preterm-suck-rhythm-matures-with-age): if feeding matures without practice, a learning-only controller can't reproduce the preterm course |
| **Controller sketch** | Coupled oscillators or a dynamic field coupled to the tongue's mechanics | Start with widely varied suck patterns and keep the ones that work | A model that predicts the next pressure and flow, rewarded by its own accuracy |

The theories aren't mutually exclusive. RSP is a learning mechanism, and it could be the selection criterion that NGST
leaves vague. Ravid-Roth et al. present it as building on DST rather than replacing it. So P1's comparison may show which
mix fits, rather than a single winner.

## Intrinsic Motivation

No entries yet.

[Research plan](./README.md)
