# From Cells to Fields: A Primer on Development for Artie

[Research plan](./README.md) | [Theories](./theories.md) | [Research glossary](./research-glossary.md)

**Status:** first draft, written by AI, and then edited by hand. Claims marked *(check)* still need checking against the sources. Every DOI in the [references](#references) has been checked against Crossref, but whether each source says what it is cited for has not.

## Why this document exists

In case you have an engineering background instead of a biology one, or if you just need a refresher, this document serves as a succinct (but hopefully still approachable) primer on the biology needed to understand current theories of human motor skill development.

## Overview

This document attempts to synthesize the following three levels of abstraction into one coherent story for background reading:

1. **[Cells and tissues](#part-1-building-a-body-and-a-nervous-system).** How one fertilized cell becomes a body, and in particular a nervous system. This is the *M* (molecular) and *C* (cellular) end of the [levels of abstraction](./research-glossary.md#observables-and-level-of-abstraction).
2. **[Selection](#part-2-neuronal-group-selection).** The nervous system that Part 1 builds is overgrown, varied and partly random. NGST (Neuronal Group Selection Theory - TODO: Link or cite me) says that development from there on is mostly a matter of *selecting* from that variety. This is the *C* to *N* (neural systems) range.
3. **[Dynamics](#part-3-from-dynamic-systems-to-dynamic-fields).** Once there is a working nervous system, DST (Dynamic Systems Theory - TODO: Link or cite me) describes how behavior unfolds in time, with Dynamic Field Theory (DFT) being the concrete mechanism behind it, framed in terms of populations of neurons. This is the *N* to *B* (behavior) range.

Two ideas recur throughout and are worth noticing:

- **Attractors.** Stable states that a system returns to when disturbed.
- **Local excitation, lateral inhibition.** "Help your neighbors, suppress those farther away."

---

## Part 1: Building a body and a nervous system

### 1.1 The problem: no blueprint

A human starts as one cell, and about 38 weeks later is a newborn with some 10<sup>12</sup> cells *(check)* and around 86 billion neurons *(check)*. The genome holds roughly 20,000 protein-coding genes. Even if somehow one gene corresponded to one synapse, that is nowhere near enough information to say outright where each cell goes, let alone each of the 10<sup>14</sup> or so synapses of an adult brain *(check)*.

So the genome is not a literal blueprint. It is closer to a set of *local rules* that every cell carries: *if you sense this, become that; if your neighbor does this, do that*. The shape of the body comes out of many cells following these rules at once, in contact with each other and with the physical forces around them. Biologists call this process **epigenesis**.

### 1.2 What a cell can do

Almost everything in development comes from a short list of things cells do:

| Term | Explanation | Example in the nervous system |
|---|---|---|
| **Cell Division** | One cell becomes two. | Neural stem cells dividing to make neurons. |
| **Differentiation** | A generic (stem) cell commits to a type, by switching on one set of genes and off another. | A precursor becoming a motor neuron rather than an interneuron. |
| **Migration** | A cell moves to a new place. Cells that are able to move are said to be **motile**. | Young cortical neurons climbing radial glia to their layer. |
| **Adhesion and shape change** | Cells stick to particular neighbors, and squeeze or stretch. | A flat sheet of cells rolling up into the neural tube. |
| **Signaling** | A cell releases molecules that other cells detect. | Sonic hedgehog (yes, that's actually the molecule's accepted name) from the floor of the neural tube. |
| **Apoptosis** | A cell kills itself in a tidy, programmed way. | About half of many populations of neurons dying before birth. |

**Cell fate as an attractor.** Which type a cell becomes is decided by a **gene regulatory network**: genes whose products switch other genes on and off. A network like that has stable patterns of gene expression that it settles into and returns to when disturbed. Kauffman (1969) proposed that cell types *are* these stable patterns, and Huang et al. (2005) found evidence for it in blood cells: cells pushed toward one fate by different routes ended up in the same expression state. In the language of dynamic systems, cell types are **attractors** of the network's dynamics.

Waddington's famous metaphor, the **epigenetic landscape**, makes the same point: a ball (the cell) rolls down a landscape of branching valleys (the fates). Early on it can go any direction; once it is in a valley it is hard to push out. If this sounds eerily familiar, perhaps you are thinking of gradient descent - and that mindpicture is a useful one to hold onto.

### 1.3 Signals and patterns

Cells differentiate with each other into **tissues** - whole contiguous blocks of the same type of cell, interspersed with other (often supporting) types of cells into one homogenous landscape, e.g., skin. (TODO: Help me understand - do cells typically migrate to the right place and then differentiate? Or do they typically differentiate and then migrate? It seems like neurons do the latter, but most cells would have difficulty doing that I should think) The first step (again, is that true?) for this process is *differentiation*, and there are three main mechanisms that are involved:

**Positional information and morphogens.** A **morphogen** is a signaling molecule released from a source, which spreads out so that its concentration falls with distance. Cells read the local concentration and respond with different genes at different thresholds: high concentration, fate A; medium, fate B; low, fate C. TODO: Draw a figure showing this. Wolpert (1969) called this **positional information** and illustrated it with the "French flag": a line of cells becomes blue, white, and red from one gradient and two thresholds. In the neural tube, Sonic hedgehog from the floor and BMP and Wnt proteins from the roof set up opposing gradients, and the cells between them become different kinds of neurons in stripes: motor neurons near the floor, sensory relay neurons near the roof.

**Self-organized patterns.** Gradients need a source to already be in the right spot first. Turing (1952) showed that patterns can also arise from nothing but a uniform start. Take two chemicals that diffuse: an **activator** that makes more of itself and of the second chemical, and an **inhibitor** that suppresses the activator and diffuses faster. A small random bump of activator grows, but the inhibitor it makes spreads further and stops other bumps forming nearby. The result is regularly spaced spots or stripes. TODO: GIF please (not sure if Markdown renderers handle GIFs...) Gierer and Meinhardt (1972) put this in its general form: **local self-enhancement plus long-range inhibition** makes patterns.

**Induction and competence.** Much of development is one tissue telling another what to become (**induction**), which only works if the receiving tissue is in a state to respond (**competence**). Competence is often open only for a limited window of time.

### 1.4 From cells to tissues

In the first weeks after fertilization, the embryo goes from a ball of cells to a layered structure through **gastrulation**, which sets up three **germ layers**:

- **Ectoderm** (outer): skin and the whole nervous system.
- **Mesoderm** (middle): muscle, bone, heart, blood.
- **Endoderm** (inner): gut lining, lungs, and the glands that come from them.

TODO: Diagram

Gastrulation also fixes the body's axes: head to tail (TODO technical terms - one of them is caudal... I think... It's been a while since A&P), back to belly, left to right. Along the head-to-tail axis, the **Hox genes** give each segment of the body (and of the hindbrain and spinal cord) an identity.

Tissues are shaped by physical mechanics as well as by genes. Sheets of cells fold because cells on one side contract; tissues buckle and stretch because of the forces between them. The body's physical properties are part of what decides its form.

### 1.5 Building the nervous system

This is the part of developmental biology that matters most for this primer. The headline is that the nervous system is built by overproduction followed by elimination, and the elimination depends on activity, which is a core tenet of NGST.

**Neural induction (weeks 3-4 after fertilization).** Part of the ectoderm becomes the **neural plate**. It does this because signals from the underlying mesoderm *block* BMP, a protein that would otherwise make it into skin: being neural is therefore, in a sense, the default *(check the "default model" framing against a current textbook)* - if an ectoderm cell does not receive BMP, it simply becomes a part of the neural plate. TODO: Figure please

**Neurulation.** The neural plate folds into the **neural tube**, which closes at about day 28 after fertilization. The front end swells into the brain's main divisions (forebrain, midbrain, hindbrain) while the rest becomes the spinal cord. Cells at the edges of the folds, the **neural crest**, migrate away and become the peripheral nervous system, among other things. A failure of the tube to close is the cause of spina bifida. TODO: Figure please (not the spina bifida part)

**Patterning.** The gradients described in 1.3 divide the tube into regions along both axes. The hindbrain, which is divided into segments called rhombomeres, will hold the circuits for breathing, sucking and swallowing that Artie project [P1](./projects/P1-oral-cavity.md) is concerned with. TODO: Figure please

**Neurogenesis and migration (roughly weeks 5-20 for the cortex) *(check timing)*.** Stem cells lining the tube divide to make neurons. In the cortex, new neurons climb along **radial glia** (long support cells that span the wall of the tube) to their final position. And yes, they literally climb. They start out being motile cells with TODO structures that allow for their motility. The cortex is built inside-out: the earliest-born neurons form the deepest layer, and later ones pass them to form the layers above. Rakic's (1988) "protomap" idea is that the stem cells already carry some information about which cortical area their neurons will belong to; input from the thalamus then refines it. TODO: Is there more recent evidence of this? This seems important, especially for something like NGST, which would benefit from having a genetic input into the initial clusters of connectivity.

**Axon guidance.** Each neuron sends out an axon (again using the same motility mechanism from above?), led by a **growth cone** that senses molecular cues and steers toward attractive ones (such as netrin) and away from repulsive ones (such as Slit and ephrins). Sperry's (1963) **chemoaffinity** hypothesis was that molecular labels set up connections precisely. It is partly right: molecular cues get axons to the right region and roughly the right place, but the fine detail is not specified this way.

**Overproduction and death.** Many populations of neurons are made in excess, and about half of them die (Oppenheim, 1991). Which ones survive depends on competition for **neurotrophic factors**, such as nerve growth factor (Levi-Montalcini, 1987), released in limited amounts by their targets (what is a target in this context? Another neuron for interneurons? A muscle? TODO). Neurons that connect well get enough and survive; the rest do not.

**Synapse formation and elimination.** Connections are also overproduced. In human visual cortex for example, synapse density peaks within the first year after birth, and in the prefrontal cortex it peaks later, then falls during childhood and adolescence *(check timing against Huttenlocher & Dabholkar, 1997)*. In muscle, each fiber starts out innervated by several motor neurons and ends up with one (Lichtman & Colman, 2000). Changeux and Danchin (1976) proposed that synapses are **selectively stabilized**: they are made in excess, and the ones that are used are kept.

**Activity before function.** The developing nervous system is active before it has anything to sense. Long before the eyes open, waves of spontaneous activity sweep across the retina, and these waves are used to sort out the connections from the two eyes (Katz & Shatz, 1996; Blankenship & Feller, 2009). The rule is roughly Hebb's: **cells that fire together wire together**. In the motor system, the spontaneous movements of the fetus produce sensory feedback that does the same job (see 2.3). This is the crucial step that ties the "hard-wired" first stage of development to the "learned" stage after it: from very early on, *the wiring is shaped by the activity it produces*.

**Critical periods.** Some of this activity-dependent wiring can happen only in a specific time window. Wiesel and Hubel (1963) showed that closing one eye of a kitten during a window early in life permanently takes over that eye's share of the visual cortex, while doing it in an adult cat has little effect. The opening and closing of these windows is itself regulated, partly by the maturation of inhibitory neurons (Hensch, 2005).

**Myelination.** Axons are wrapped in myelin, which makes them conduct faster. The wrapping process begins before birth in the brainstem and spinal cord and continues all the way into the 20s in the frontal lobes. Speed of conduction is one of the bodily "parameters" that changes with age.

#### A rough timeline

Ages are in weeks after the first day of the last menstrual period (postmenstrual age, PMA), which is how both obstetric and preterm infant studies usually count. Weeks after fertilization are about two fewer. All values are approximate and need checking *(check)*.

| PMA (weeks) | Nervous system | First behavior |
|---|---|---|
| 5-6 | Neural tube closes; brain vesicles form (TODO did we mention brain vesicles above?) | - |
| 7-8 | Motor neurons connect to muscles | First movements, "just discernible" (de Vries et al., 1982) |
| 9-10 | Cortical neurogenesis under way | **General movements** begin ([F-M1](../requirements/research/motor.md#f-m1-fetal-general-movements)) |
| 10-15 | Brainstem circuits mature | Swallowing, hand-to-face contact, then sucking movements *(check order and ages)* |
| 12-20 | Peak migration of cortical neurons | - |
| 20-40 | Synapse formation speeds up; thalamic input reaches cortex (TODO: what does this mean? You mean the thalamus inervates the cortex or that there is some signaling that happens or something else?) | Responses to sound (from about 25 weeks) *(check)* |
| 32-36 | - | Sucking, swallowing and breathing become coordinated enough to feed ([F-M2](../requirements/research/motor.md#f-m2-breathing-sucking-and-swallowing)) |
| 40 (term) | Synapse density still rising; myelination in progress | Newborn repertoire |
| 46-60 (about 6-20 weeks after term) | - | "Fidgety" general movements replace "writhing" ones (TODO: Source for these terms?) |

---

## Part 2: Neuronal Group Selection

### 2.1 Edelman's theory

Gerald Edelman (who won a Nobel Prize for work on antibodies) proposed that the brain works like the immune system: not by being *instructed* by the world, but by *selecting* from variety it already has. The immune system makes a vast range of antibodies in advance, and the ones that fit an invader are multiplied. Edelman's **Neuronal Group Selection Theory** (NGST, also called **Neural Darwinism**) applies the same logic to neurons (Edelman, 1993).

NGST has three parts:

1. **Developmental selection** builds the **primary repertoire** - TODO: What is the 'primary repertoire'?. The processes of Part 1.5 (migration, guidance, cell death, synapse formation) are partly random (due to genetic and environmental factors), so every brain, even those of identical twins, is wired differently. The result is a large, varied population of **neuronal groups**: sets of tens to thousands of strongly connected neurons that tend to fire together. (TODO: How do these 'neuronal groups' differ from 'ganglia'? I am guessing neither term is very well defined)
2. **Experiential selection** builds the **secondary repertoire** - TODO: What is the 'secondary repertoire'?. As the animal behaves, synapses between groups that contribute to useful behavior are strengthened and others weakened. What counts as useful is decided by **value systems**: diffuse projections (such as the dopamine and noradrenaline systems) that signal, in effect, "that was good" to large parts of the brain (Friston et al., 1994). TODO: This can't be all there is to this. This is very coarse grained: dopamine in a large portion of the brain can't be the sole thing that determines if something is useful, can it? Is that really what NGST claims.
3. **Reentry** links maps of the same world in different parts of the brain by ongoing, two-way signaling, so that they stay coordinated without a central supervisor. TODO: This makes absolutely no sense to me.

Two consequences are central. First, **degeneracy**: many different groups can produce the same output, so there is no one correct wiring, and a brain can lose parts and still work. Second, development is **population thinking**: it is about how a population of variants changes under selection, not about one plan being carried out.

### 2.2 How NGST follows from Part 1

NGST is not an extra assumption on top of developmental biology. It is close to a direct reading of it:

| Part 1 fact | NGST concept |
|---|---|
| Wiring is under-specified by genes and partly stochastic | Variation in the primary repertoire |
| Neurons and synapses are overproduced | The repertoire is larger than the final system needs |
| Survival depends on competition for trophic factors and on activity | Selection |
| Activity-dependent stabilization of synapses (Changeux & Danchin) | Experiential selection |
| Neuromodulator systems develop early and project diffusely | Value systems |

The difference is one of timescale and level. Cell death and synapse elimination are selection of *cells and synapses* (level *C*); NGST extends the idea to *groups of cells* and further to the behavior they produce (levels *N* and *B*).

### 2.3 Hadders-Algra's NGST of motor development

Mijna Hadders-Algra (2000, 2010, 2018) turned Edelman's general theory into a specific account of how *movement* develops, built largely on decades of studying **general movements** (GMs): the spontaneous, whole-body movements of the fetus and young infant, which Prechtl and colleagues made into a clinical tool (Einspieler & Prechtl, 2005).

Her account has two phases, which happen at different ages for different functions:

1. **Primary variability.** At first, the motor system explores. Movements are highly varied, but the variation is not adapted to the situation: the infant tries everything, whatever the context. Fetal and early infant GMs are the clearest example. The nervous system's own activity generates this variation (spinal and brainstem networks are enough to produce it), and the sensory feedback from it is used, but not yet to adapt the movement. TODO: what is it used for then?
2. **Secondary (adaptive) variability.** After a transition, which happens at a different age for each function (TODO: examples of what a 'function' is), the infant starts using feedback to select the movements that work in the current situation. The repertoire stays varied, but the variation is now *adaptive*: the infant can choose the best strategy for the task, and has others to fall back on. For postural control, for example, the infant first produces all the direction-specific postural adjustments at once, and only later picks the right one for a given perturbation ([F-M9](../requirements/research/motor.md#f-m9-sitting-posture-under-perturbation)).

The title of her 2018 review sums up the arc: development goes "from variation to the ability to vary and adapt".

A distinctive and clinically important claim is that **too little variability is a sign of damage**. Infants with brain lesions often show stereotyped GMs ("cramped-synchronized" movements, or the absence of fidgety movements), which predict cerebral palsy well (Einspieler & Prechtl, 2005). In NGST terms, the lesion has shrunk the primary repertoire, so there is less to select from.

### 2.4 Selection in a working system

Edelman's group built simulated and robotic models (the "Darwin" series) to show selection working. The one closest to Artie's concerns is Sporns and Edelman (1993), *Solving Bernstein's problem*. Bernstein's problem is that a body has far more degrees of freedom (joints, muscles, motor units) than any task requires, so something has to decide how to use them. Sporns and Edelman's answer is to start with a varied repertoire of movements, let a value signal pick out those that achieve a goal, and let synaptic change make the chosen ones more likely. Coordination then emerges by selection, without anyone working out the solution.

### 2.5 What NGST leaves open

NGST says a lot about **which** circuits survive, and why there is variety to choose from. It says much less about:

- **What a "neuronal group" is**, precisely. The definition is functional and loose.
- **What the value systems compute**, and what counts as success for a newborn. (RSP's answer, sensorimotor predictability, is one candidate: see [the comparison in theories.md](./theories.md#comparing-dst-ngst-and-rsp).)
- **How behavior unfolds moment to moment.** A repertoire is a set of possibilities. Selection changes which ones are likely. But the process of selecting a candidate circuit from the repertoire is not enough, when coupled to a body and a world, to explain a particular movement at a particular time, or why that movement is stable, in all its finer details.

That last gap is the handover to Part 3. Selection operates on the **structure** of the system (which connections exist and how strong they are), on a slow timescale. Dynamics describe what that structure **does**, on a fast timescale. A complete account needs both, and the next part describes the dynamics.

---

## Part 3: From dynamic systems to dynamic fields

### 3.1 Dynamic Systems Theory in brief

DST is a set of ideas from mathematics and physics (the theory of dynamical systems, and Haken's synergetics TODO: Is it specifically Haken's synergetics? Or was it just chaos in general?), applied to development mainly by Esther Thelen, Linda Smith, Scott Kelso and Gregor Schöner (Thelen & Smith, 1994; Smith & Thelen, 2003; Spencer et al., 2011).

From that background, you'll need a few concepts:

- **State** and **dynamics.** The *state* is a set of numbers describing the system at a specific time. The *dynamics* are the rules for how the state changes, written as a rate of change that depends on the current state:

  $\dot{x} = f(x)$

  with the Newtonian notation for time derivitives ($\dot{x}$) being the most common in dynamics texts (instead of the Leibniz notation you may have more familiarity with: TODO, also check my memory on the dot being a Newton thing).
- **Attractor.** An *attractor* is a state the system moves toward and returns to after a small disturbance. A **fixed point** attractor is a resting state; a **limit cycle** is a stable rhythm, such as a steady suck rhythm or a stable walking gait. **Stability** is how strongly the system returns: a deep valley in Waddington's landscape, rather than a shallow one.
- **Collective variable** (or **order parameter**). A single variable that captures the coordination of many parts. The classic example is the relative phase between two rhythmically moving fingers (see the HKB model below).
- **Control parameter.** A *control parameter* is something that changes the dynamics of the system without specifying the outcome, such as how fast the fingers are moving, the weight of an infant's legs, or the flow rate of a nipple. TODO: What do you mean by outcome? You mean what state we fall back to?
- **Bifurcation** (or **phase transition**). A qualitative change in which attractor states the system exhibits as a control parameter changes smoothly: one attractor disappears, or splits into two. Near a bifurcation, stability falls, so the system becomes **more variable** and slower to recover from disturbances. These are the measurable signs that a transition is coming (TODO: Is that true? From the mathematics of nonlinear systems?). TODO: The classic example of bifurcation is a laser, but is there something more everyday or easy to imagine that we can give as an example?


TODO: We need a section right here that actually explains DST, as opposed to just expecting the reader to piece it together from a glossary. Keep the following definition somewhere in there though:
- **Multiple timescales.** The same principles apply to fast change (a single reach), slower change (learning over a session), and slowest change (development over months), and the timescales are linked: what happens in each reach changes the landscape for the next.


DST pioneers have had quite a successful run of experimental findings. Here we will discuss just two of them.

**The HKB model.** Kelso found that people who wiggle their index fingers in "anti-phase" (one left while the other goes right) switch spontaneously to "in-phase" (both left together) when they speed up, but not the other way round. Haken, Kelso and Bunz (1985) wrote down a dynamics equation for the relative phase $\phi$ that reproduces this:

$\dot{\phi} = -a\sin\phi - 2b\sin 2\phi$

The ratio $b/a$ falls as movement frequency rises; below a critical value, the anti-phase attractor disappears, and the system has to move to the in-phase one. The model also predicted that variability in relative phase would rise just before the switch, and it does (Schöner & Kelso, 1988).

TODO: Diagram (don't copy from the paper - just do a made up one and state that it's made up data since we don't want to have to get permission to reproduce the exact image if there is one).

Perhaps the most famous example of framing development in DST terms comes from newborn stepping: held upright with their feet on a surface, newborn infants make stepping movements, which disappear at about two months and return just before walking emerges. The traditional explanation was that the newborns were simply walking using some sort of pre-programmed reflex (from a **central pattern generator** or **CPG**) and that as the cortex matures, it suppresses this reflex (and then later has to work out the proper way to do it from scratch). Thelen and Fisher (1982) showed that the infants who stopped stepping soonest were those whose legs had gained the most fat, and Thelen et al. (1984) showed that putting the legs in water *brings stepping back*, while adding weights makes it disappear. Therefore, in this framing, leg mass is a control parameter and the "lost" behavior was the body putting fat on faster than its muscle development could keep up with, not the brain changing ([F-M10](../requirements/research/motor.md#f-m10-newborn-stepping)).

### 3.2 What DST needs that it doesn't have

DST's strength is also its weakness. It is a framework for describing change, which can be applied to almost anything. This makes it hard to pin down and falsify, as [theories.md](./theories.md#comparing-dst-ngst-and-rsp) notes. And the early DST work mostly picked collective variables from behavior (relative phase, step rate) and left the nervous system out. That leaves two problems:

1. **Where are the dynamics?** If behavior has attractors, something physical must be their cause. Some behaviors can be replicated in model systems without even requiring a nervous system (for example, a slinky can "walk" down a stair case - and see TODO for a walking "robot" that relies entirely on mechanics to achieve a stable gait down a ramp). For behavior that is coupled tightly to the body (finger wagging, stepping), that means we may not even need to invoke neurons. But for more complicated behaviors that depend on sensory input, for example, the attractors have to be the result of populations of neurons.
2. **What about representation?** Infants remember where a toy was hidden, choose between two targets, and learn preferences - that is, they *represent* the world in their mind. Classic DST avoided talk of representation. But a theory of cognitive development needs either this concept or something that does its job: a state that stands for "the toy is on the left", which is stable, and can persist after the toy has gone.

The answer is in something called Dynamic Field Theory, which answers both points by moving the dynamics into populations of neurons, while keeping every concept from DST. In this way, DFT is the mechanistic explanation for the DFT framework, when applied to a nervous system.

### 3.3 Dynamic Field Theory

**From neurons to fields.** A single neuron is noisy and its firing is somewhat ambiguous. In almost all cases, what reliably predicts behavior is the activity of a *population* of neurons: for example, a population of motor cortex neurons, each tuned to a preferred direction, jointly predicts the direction of an upcoming reach (Georgopoulos et al., 1986). DFT takes this population view as its starting point. Instead of modeling individual neurons, it describes: **activation** $u(x,t)$ over a **feature dimension** $x$: reach direction, location in the visual field, the frequency of a sound, the pressure in the oral cavity, etc. Activation at each value of $x$ stands for how strongly the population is "voting" for that value right now. Such distributions can be estimated from recordings of real neurons (Jancke et al., 1999).

TODO: Figure, showing this concept (the paragraph above)

The equation for a field, from Amari (1977) and closely related to Wilson and Cowan (1973), is (TODO: Boxes with colors and arrows to explain each term of the equation):

$$
\tau \dot{u}(x,t) = -u(x,t) + h + s(x,t) + \int w(x - x')\,\sigma\big(u(x',t)\big)\,dx' + \text{noise}
$$

Term by term:

- $\tau$ is a **time constant**: how quickly the field responds (tens of milliseconds for neural populations). $\tau$ gets the whole thing into units of activation, scaled by whatever value is appropriate - again, typically tens of milliseconds.
- $-u(x,t)$ makes activation **relax** toward a resting value. Without the other terms, the field would sit at its resting level $h$. I.e., without the other terms, (and igoring the time constant), we have a differential equation of this form (TODO), which has a solution like this: TODO. E.g., TODO: Show the graph
- $h$ is the **resting level**, a negative number, so that with no input the field is below threshold and inactive. (TODO: What threshold?)
- $s(x,t)$ is **input**, from the senses or from other fields.
- $\sigma(u)$ is a **sigmoid** function where about 0, it is below threshold, and about 1 it is above it. In other words, this causes the integral to go to zero when activation is below threshold.
- $w(x-x')$ is the **interaction kernel**, and it is the heart of DFT. It is **local excitation and lateral inhibition**: positive for nearby values of $x$ (sites that encode similar values excite each other) and negative for distant ones (sites that encode different values inhibit each other). A common form is a difference of two Gaussians, wide inhibition subtracted from narrow excitation, sometimes plus inhibition across the whole field.

> Something that helps me understand this equation: x is NOT a physical dimension like in normal field equations. It is a feature space. In this case, we have shown a one dimensional space (so x is a real number from negative infinity to positive infinity). But in general, it is a vector of features. In this way, the field equation is not emerging as an integral equation over the membrane potentials of a neural network, or rather, not directly.

This kernel is the same rule as the Turing and Gierer-Meinhardt mechanisms in Part 1.3, applied to a different substrate: there, chemicals spreading through tissue; here, neurons exciting and inhibiting each other across a map. In both cases, it turns a smooth input into a localized, self-stabilizing pattern.

**Peaks are the units of representation.** With a strong enough kernel, the field has two kinds of attractor: a flat state below threshold, and a localized **peak** of activation above threshold. A peak at $x = 30°$ *is* the representation "reach toward 30°". It is stable: noise and small changes in input don't destroy it, because the peak's own excitation holds it up and its inhibition suppresses rivals. This is how DFT gives DST's attractors a home in the nervous system.

**Instabilities are the decisions.** Changes in input or parameters move the field through bifurcations, and each one does a cognitive job (Schöner & Spencer, 2016):

| Instability | What happens | What it does |
|---|---|---|
| **Detection** | Input rises until the flat state becomes unstable and a peak forms | Decides that something is there |
| **Reverse detection** | Input falls until the peak can't sustain itself and collapses | Decides that it has gone |
| **Selection** | Two inputs compete; inhibition lets only one peak form, and the other is suppressed | Chooses between alternatives |
| **Memory** | With strong enough excitation, a peak stays up after its input is removed | Holds information over a delay: working memory |
| **Boost-driven detection** | A uniform rise in resting level $h$ pushes weak sub-threshold activation into a peak | Turns a prepared but inactive choice into action ("go") |

Because the field's state changes continuously but these transitions are sudden, DFT can explain both graded effects (how long a decision takes, how accurate it is) and discrete ones (which target is chosen), from one mechanism.

**Memory traces: learning on a slower timescale.** Each field can have a **memory trace** $u_l(x,t)$ that slowly builds up wherever the field has had peaks, and slowly decays elsewhere. A simplified form (see Schöner & Spencer, 2016, for the usual one):

$$
\tau_l \dot{u}_l(x,t) = \sigma\big(u(x,t)\big)\big(-u_l(x,t) + 1\big) - \lambda\,u_l(x,t), \qquad \tau_l \gg \tau
$$

TODO: What is lambda? A decay constant? I understand the sigma term is the kernel, and the tau being much larger makes this equation's contribution to the field equation small at any given instant.

The trace is fed back into the field as extra input, so that places where peaks formed before are easier to activate again. This is a form of Hebbian learning, and it is where a field's history (and so development) lives: the fast dynamics make decisions; the slow trace accumulates them.

**Building architectures.** Real tasks use many fields coupled together: fields of two or more dimensions (such as location by color), fields that project into each other, and zero-dimensional fields, called **nodes**, that act as switches for behaviors and their completion. These have been used to control robots (Schöner et al., 1995), and there is software for building them, *cedar* (Lomp et al., 2016). Sandamirskaya (2014) shows how the same architectures could run on neuromorphic hardware.

My own personal reservation with DFT is that it is not emergent. It doesn't arise naturally from populations of neurons. Or rather, it kind of does - the activations of populations of neurons can be modeled by the field equation - it is a valid equation in that sense. It's just that the activation is entirely made up: x is something you *decide* exists in the brain. In some cases, there is evidence to suppose that it literally does exist (TODO: The reach direction evidence I think). But there doesn't have to be. You are free to choose any parameter (or set of parameters) and then model behavior as if a population of neurons exists somewhere in the brain that is activating or inhibiting along the dimensions of that feature space, even if there is no evidence to suppose that such a population of neurons exists at all. It is nicer if we could somehow determine what feature spaces exist in the central nervous system, and then build up DFT from that. In some cases, such as parts of the visual cortex, this is somewhat tractable, but I think in general, it is analagous to the "black box" problem of artifical neural networks, where understanding the internal representation of the network is as yet, an unsolved problem (at least, to anyone's satisfaction - we literally do know the internal representations, since they exist in their entirety on harddrives; the problem is just that a human mind has trouble understanding them). See this very cool paper on doing exactly this in the mammalian head direction circuit TODO: Chaudhuri, R., Gerçek, B., Pandey, B., Peyrache, A., & Fiete, I. (2019). The population dynamics of a canonical cognitive circuit. Neuroscience. https://doi.org/10.1101/516021.

### 3.4 How DST concepts map onto DFT

| DST concept | Its form in DFT |
|---|---|
| State | The activation pattern over all the fields. Summing all the terms of the field equation gives the activation value over the feature space of interest. That spread of value is the state the system is currently in. E.g., if there is no peak above threshold, the state is in its resting state. |
| Attractor | A self-stabilized peak, or the flat sub-threshold state |
| Stability | How strongly the field's interactions restore a peak after a disturbance TODO: Which parameters |
| Collective variable | The location and strength of a peak: one number standing for a whole population |
| Multiple timescales | The field's $\tau$ (decisions), the memory trace's $\tau_l$ (learning), and slow change in parameters (development) |
| Variability near a transition | Noise has more effect when the field is close to an instability |
| Developmental change | A slow, continuous change in a parameter, which moves the field across an instability |

The last row is DFT's account of development. The usual version is the **spatial precision hypothesis**: as children get older, excitation in their fields gets stronger and more focused, so peaks become narrower and more stable (Schutte et al., 2003). Nothing new is added; one parameter changes, and qualitatively new behavior appears when it crosses an instability.

### 3.5 Worked example: the A-not-B error

Piaget found that infants of about 8-10 months who have watched a toy hidden at location A, and found it there several times, will search at A again even after watching it being hidden at B. Piaget explained it as an immature concept of object permanence. DFT explains it like this (Thelen et al., 2001):

- The field represents **where to reach**: its dimension $x$ is *reach direction*.
- The field gets three kinds of input: a **task input** from the two identical covers, which is weak and the same at A and at B; a **specific input** from watching the toy hidden at B, which is strong but brief; and the **memory trace** built up by the earlier reaches to A.
- During the delay before the infant is allowed to reach, the field has to hold a peak at B on its own.
- In **younger infants**, the field's interactions are too weak to sustain a peak without input, so the peak at B fades during the delay, and the memory trace at A wins.
- In **older infants**, stronger interactions sustain the peak at B through the delay, and they reach correctly.

Interestingly, this nails DST down enough to makes predictions that the traditional Piaget concept account does not: longer delays should make the error more likely (because the specific input will decay towards zero); more distinctive covers should reduce the error (because the task input becomes differentiated instead of uniform for A and B); and changing the infant's posture between the A and B trials should reduce the error (because the memory trace was built in a different body configuration, and therefore will be close to zero in the new body posture). Smith et al. (1999) found that standing the infant up for the B trials did reduce the error. Schöner and Thelen (2006) used the same approach to explain infant **habituation**, the drop in looking at something seen repeatedly, which underlies many of the [findings](../requirements/research/README.md) of interest to the Artie Project.

### 3.6 Where NGST and DFT meet

While NGST and DST are typically presented as alternatives, this need not be the case. In fact, Thelen and Smith actually recommended Edelman's original version of NGST as their preferred real-world mechanism for DST in the 90s:

> [We] suggest a *neurologically plausible* mechanism of the ontogeny of cognition and action that is entirely harmoniuous with general dynamic principles. To do this we invoke the selectionist theory of Gerald M. Edelman (1987, 1988, 1992), an inclusive and elegant account that encompasses embryology, neuroembryology, and behavior. Edelman's *theory of neuronal group selection* fits our basic requirement for a plausible account of ontogeny: that there be no homunculus in the brain or in the genes directing the process.

TODO: Citation (p.xx-xxi in *A Dynamic Systems Approach to the Development of Cognition and Action* Copyright 1994 MIT, Esther Thelen and Linda B. Smith)

Since then, DFT has become the *de facto* implementation mechanism for DST, and the theories have thence diverged. TODO: Double check the history here

Nevertheless, Parts 2 and 3 of this work describe different timescales of the same system, which makes them easier to combine than they first appear:

| | NGST | DFT |
|---|---|---|
| Timescale | Slow: weeks to months | Fast: tens of milliseconds to seconds, plus the slower memory trace |
| What changes | Which connections exist, and how strong they are | Activation, given the connections |
| Variability | The raw material for behavior selection | Noise |
| Main concern | Where the repertoire comes from, and how it is narrowed | How a repertoire produces stable, flexible behavior |

One way to put them together: **selection shapes the kernel, the inputs and the memory traces; dynamics run on what selection has shaped**. An early field with broad, weak interactions and a lot of noise would produce varied,
unstable activity that is not tuned to the situation: Hadders-Algra's primary variability. Value-gated changes to the
memory traces and to the coupling between fields, accumulated over many episodes, would then make some peaks easier
to form in some contexts than in others: secondary variability. In this picture, NGST's "transition" and DFT's
"developmental change in a parameter" are two descriptions of the same thing.

There are real disagreements this does not resolve:

- **Central pattern generators.** Brainstem and spinal networks generate rhythms (breathing, sucking, stepping) by
  themselves (Marder & Bucher, 2001; for feeding, Barlow, 2009). Classic DST plays down central programs, which
  is the tension noted in [P1's constraint ledger](./projects/P1-oral-cavity.md#constraint-ledger). DFT does not
  rule out pattern generators: a pattern generator is a limit-cycle attractor in a small neural network, which is a
  dynamical system in its own right. The disagreement is over how much the pattern is shaped by the network and how
  much by the body and the environment, which is an empirical question.
- **What selects.** DFT's memory trace strengthens whatever happened, good or bad. NGST requires a value signal. A
  combined model needs to say what the value is, which is where RSP comes in.

### 3.7 What this means for P1

*(Proposed by AI; for discussion.)* For a [P1](./projects/P1-oral-cavity.md) controller, this suggests:

- **Rhythm** from oscillator dynamics standing in for the brainstem pattern generators: sucking, swallowing and
  breathing as coupled oscillators, whose coordination (relative phase) is a collective variable in the HKB sense.
  Vice and Gewolb's "islands of stability" ([F-M2](../requirements/research/motor.md#f-m2-breathing-sucking-and-swallowing))
  are attractors of this kind.
- **Selection of a suck pattern** (strength, rate, burst length) by a field over those dimensions, with input from
  intraoral pressure and milk flow, and a memory trace that builds up for patterns that have worked.
- **Development** as slow change in a few parameters with postmenstrual age (interaction strength, coupling between the
  oscillators, conduction delay), chosen to cross the right instabilities at roughly the right ages, which can then be
  tested against the preterm course ([F-M16](../requirements/research/motor.md#f-m16-preterm-suck-rhythm-matures-with-age)).
- **NGST and DST as variants of one architecture**, differing in where the variation comes from and what changes it,
  rather than as two unrelated controllers. Whether that is a fair comparison of the theories, or blurs them, is a
  question for the [plausibility protocol](./projects/P1-oral-cavity.md#p1-bp1-plausibility-protocol-for-f-m2).

---

## Open questions for the next draft

- How much of Part 1 does a reader actually need? It could be cut to 1.5 alone, with the rest as an appendix.
- Should RSP get its own part, or does it belong in 2.5 and 3.6 as the candidate value signal?
- Section 3.6 is the most speculative part. Is the synthesis worth keeping, or should the primer stay neutral and
  leave it to P1?
- The timeline table needs checking against a current developmental neuroscience textbook, and against the findings'
  own sources.
- Should the new references go into [references.bib](./references.bib) now, or only once they are cited by a theory
  entry?

## Glossary

| Term | Meaning here |
|---|---|
| Attractor | A state a system returns to after small disturbances |
| Bifurcation | A qualitative change in a system's attractors as a parameter changes smoothly |
| Competence | A tissue's ability to respond to an inducing signal, often open only for a limited window |
| Control parameter | A variable that changes a system's dynamics without specifying its outcome |
| Critical period | A window during which experience has an outsized and lasting effect on wiring |
| Degeneracy | Different structures producing the same function |
| General movements (GMs) | Spontaneous whole-body movements of the fetus and young infant |
| Interaction kernel | In DFT, how strongly each part of a field excites or inhibits each other part |
| Memory trace | In DFT, slowly accumulated activation that biases a field toward where it has been active |
| Morphogen | A signaling molecule whose concentration gradient tells cells where they are |
| Neuronal group | A strongly connected set of neurons that tends to act as a unit |
| Peak | In DFT, a localized, self-stabilized region of above-threshold activation: the unit of representation |
| Primary / secondary repertoire | In NGST, the variety produced by development, and the variety after selection by experience |
| Primary / secondary variability | In Hadders-Algra's NGST, non-adaptive exploratory variation, and adaptive variation |
| Value system | In NGST, diffuse neuromodulatory projections that signal whether an outcome was good |

## References

Entries already in [references.bib](./references.bib) are shown with their key. The rest are new and would need adding
if kept. All DOIs were checked against Crossref on 2026-12-16.

**Part 1: Developmental biology**

- Blankenship, A. G., & Feller, M. B. (2009). Mechanisms underlying spontaneous patterned activity in developing neural circuits. *Nature Reviews Neuroscience*. DOI [10.1038/nrn2759](https://doi.org/10.1038/nrn2759)
- Changeux, J.-P., & Danchin, A. (1976). Selective stabilisation of developing synapses as a mechanism for the specification of neuronal networks. *Nature*. DOI [10.1038/264705a0](https://doi.org/10.1038/264705a0)
- de Vries, J. I. P., Visser, G. H. A., & Prechtl, H. F. R. (1982). The emergence of fetal behaviour. I. Qualitative aspects. *Early Human Development*. DOI [10.1016/0378-3782(82)90033-0](https://doi.org/10.1016/0378-3782(82)90033-0)
- Gierer, A., & Meinhardt, H. (1972). A theory of biological pattern formation. *Kybernetik*. DOI [10.1007/BF00289234](https://doi.org/10.1007/BF00289234)
- Hensch, T. K. (2005). Critical period plasticity in local cortical circuits. *Nature Reviews Neuroscience*. DOI [10.1038/nrn1787](https://doi.org/10.1038/nrn1787)
- Huang, S., Eichler, G., Bar-Yam, Y., & Ingber, D. E. (2005). Cell fates as high-dimensional attractor states of a complex gene regulatory network. *Physical Review Letters*. DOI [10.1103/PhysRevLett.94.128701](https://doi.org/10.1103/PhysRevLett.94.128701)
- Huttenlocher, P. R., & Dabholkar, A. S. (1997). Regional differences in synaptogenesis in human cerebral cortex. *Journal of Comparative Neurology*. *(DOI to add)*
- Katz, L. C., & Shatz, C. J. (1996). Synaptic activity and the construction of cortical circuits. *Science*. DOI [10.1126/science.274.5290.1133](https://doi.org/10.1126/science.274.5290.1133)
- Kauffman, S. A. (1969). Metabolic stability and epigenesis in randomly constructed genetic nets. *Journal of Theoretical Biology*. DOI [10.1016/0022-5193(69)90015-0](https://doi.org/10.1016/0022-5193(69)90015-0)
- Levi-Montalcini, R. (1987). The nerve growth factor 35 years later. *Science*. DOI [10.1126/science.3306916](https://doi.org/10.1126/science.3306916)
- Lichtman, J. W., & Colman, H. (2000). Synapse elimination and indelible memory. *Neuron*. DOI [10.1016/S0896-6273(00)80893-4](https://doi.org/10.1016/S0896-6273(00)80893-4)
- Oppenheim, R. W. (1991). Cell death during development of the nervous system. *Annual Review of Neuroscience*. DOI [10.1146/annurev.ne.14.030191.002321](https://doi.org/10.1146/annurev.ne.14.030191.002321)
- Rakic, P. (1988). Specification of cerebral cortical areas. *Science*. DOI [10.1126/science.3291116](https://doi.org/10.1126/science.3291116)
- Sperry, R. W. (1963). Chemoaffinity in the orderly growth of nerve fiber patterns and connections. *PNAS*. DOI [10.1073/pnas.50.4.703](https://doi.org/10.1073/pnas.50.4.703)
- Turing, A. M. (1952). The chemical basis of morphogenesis. *Philosophical Transactions of the Royal Society B*. DOI [10.1098/rstb.1952.0012](https://doi.org/10.1098/rstb.1952.0012)
- Wiesel, T. N., & Hubel, D. H. (1963). Single-cell responses in striate cortex of kittens deprived of vision in one eye. *Journal of Neurophysiology*. DOI [10.1152/jn.1963.26.6.1003](https://doi.org/10.1152/jn.1963.26.6.1003)
- Wolpert, L. (1969). Positional information and the spatial pattern of cellular differentiation. *Journal of Theoretical Biology*. DOI [10.1016/S0022-5193(69)80016-0](https://doi.org/10.1016/S0022-5193(69)80016-0)
- For a textbook treatment of all of Part 1: Gilbert and Barresi, *Developmental Biology*, or Wolpert et al., *Principles of Development* (any recent edition). *(Pick one and check sections against it.)*

**Part 2: Neuronal group selection**

- Edelman, G. M. (1993). Neural Darwinism: Selection and reentrant signaling in higher brain function. *Neuron*. DOI [10.1016/0896-6273(93)90304-a](https://doi.org/10.1016/0896-6273(93)90304-a) (`edelman-darwinism`)
- Einspieler, C., & Prechtl, H. F. R. (2005). Prechtl's assessment of general movements: A diagnostic tool for the functional assessment of the young nervous system. *Mental Retardation and Developmental Disabilities Research Reviews*. DOI [10.1002/mrdd.20051](https://doi.org/10.1002/mrdd.20051)
- Friston, K. J., Tononi, G., Reeke, G. N., Sporns, O., & Edelman, G. M. (1994). Value-dependent selection in the brain: Simulation in a synthetic neural model. *Neuroscience*. DOI [10.1016/0306-4522(94)90592-4](https://doi.org/10.1016/0306-4522(94)90592-4)
- Hadders-Algra, M. (2000). The Neuronal Group Selection Theory: a framework to explain variation in normal motor development. *Developmental Medicine & Child Neurology*. DOI [10.1111/j.1469-8749.2000.tb00714.x](https://doi.org/10.1111/j.1469-8749.2000.tb00714.x) (`haddersalgra-ngst`)
- Hadders-Algra, M. (2010). Variation and variability: Key words in human motor development. *Physical Therapy*. DOI [10.2522/ptj.20100006](https://doi.org/10.2522/ptj.20100006) (`haddersalgra-variation`)
- Hadders-Algra, M. (2018). Early human motor development: From variation to the ability to vary and adapt. *Neuroscience & Biobehavioral Reviews*. DOI [10.1016/j.neubiorev.2018.05.009](https://doi.org/10.1016/j.neubiorev.2018.05.009) (`haddersalgra-early`)
- Sporns, O., & Edelman, G. M. (1993). Solving Bernstein's problem: A proposal for the development of coordinated movement by selection. *Child Development*. DOI [10.2307/1131321](https://doi.org/10.2307/1131321)

**Part 3: Dynamic systems and dynamic fields**

- Amari, S. (1977). Dynamics of pattern formation in lateral-inhibition type neural fields. *Biological Cybernetics*. DOI [10.1007/BF00337259](https://doi.org/10.1007/BF00337259)
- Barlow, S. M. (2009). Central pattern generation involved in oral and respiratory control for feeding in the term infant. DOI [10.1097/MOO.0b013e32832b312a](https://doi.org/10.1097/MOO.0b013e32832b312a) (`barlow-cpg`)
- Georgopoulos, A. P., Schwartz, A. B., & Kettner, R. E. (1986). Neuronal population coding of movement direction. *Science*. DOI [10.1126/science.3749885](https://doi.org/10.1126/science.3749885)
- Haken, H., Kelso, J. A. S., & Bunz, H. (1985). A theoretical model of phase transitions in human hand movements. *Biological Cybernetics*. DOI [10.1007/BF00336922](https://doi.org/10.1007/BF00336922)
- Jancke, D., et al. (1999). Parametric population representation of retinal location: Neuronal interaction dynamics in cat primary visual cortex. *Journal of Neuroscience*. DOI [10.1523/JNEUROSCI.19-20-09016.1999](https://doi.org/10.1523/JNEUROSCI.19-20-09016.1999)
- Lomp, O., et al. (2016). Developing Dynamic Field Theory architectures for embodied cognitive systems with cedar. *Frontiers in Neurorobotics*. DOI [10.3389/fnbot.2016.00014](https://doi.org/10.3389/fnbot.2016.00014) (`lomp-architectures`)
- Marder, E., & Bucher, D. (2001). Central pattern generators and the control of rhythmic movements. *Current Biology*. DOI [10.1016/S0960-9822(01)00581-4](https://doi.org/10.1016/S0960-9822(01)00581-4)
- Sandamirskaya, Y. (2014). Dynamic neural fields as a step toward cognitive neuromorphic architectures. *Frontiers in Neuroscience*. DOI [10.3389/fnins.2013.00276](https://doi.org/10.3389/fnins.2013.00276)
- Schöner, G., Dose, M., & Engels, C. (1995). Dynamics of behavior: Theory and applications for autonomous robot architectures. *Robotics and Autonomous Systems*. DOI [10.1016/0921-8890(95)00049-6](https://doi.org/10.1016/0921-8890(95)00049-6)
- Schöner, G., & Kelso, J. A. S. (1988). Dynamic pattern generation in behavioral and neural systems. *Science*. DOI [10.1126/science.3281253](https://doi.org/10.1126/science.3281253)
- Schöner, G., Spencer, J. P., & the DFT Research Group (2016). *Dynamic Thinking: A Primer on Dynamic Field Theory*. Oxford University Press. DOI [10.1093/acprof:oso/9780199300563.001.0001](https://doi.org/10.1093/acprof:oso/9780199300563.001.0001). **The** textbook for Part 3, with exercises and simulators.
- Schöner, G., & Thelen, E. (2006). Using dynamic field theory to rethink infant habituation. *Psychological Review*. DOI [10.1037/0033-295X.113.2.273](https://doi.org/10.1037/0033-295X.113.2.273) (`dft-habituation`)
- Schutte, A. R., Spencer, J. P., & Schöner, G. (2003). Testing the dynamic field theory: Working memory for locations becomes more spatially precise over development. *Child Development*. DOI [10.1111/1467-8624.00614](https://doi.org/10.1111/1467-8624.00614)
- Smith, L. B., & Thelen, E. (2003). Development as a dynamic system. *Trends in Cognitive Sciences*. DOI [10.1016/S1364-6613(03)00156-6](https://doi.org/10.1016/S1364-6613(03)00156-6) (`dst-tics-2003`)
- Smith, L. B., Thelen, E., Titzer, R., & McLin, D. (1999). Knowing in the context of acting: The task dynamics of the A-not-B error. *Psychological Review*. DOI [10.1037/0033-295X.106.2.235](https://doi.org/10.1037/0033-295X.106.2.235)
- Spencer, J. P., et al. (2011). Twenty years and going strong: A dynamic systems revolution in motor and cognitive development. *Child Development Perspectives*. DOI [10.1111/j.1750-8606.2011.00194.x](https://doi.org/10.1111/j.1750-8606.2011.00194.x) (`spencer-dynamic`)
- Thelen, E., & Fisher, D. M. (1982). Newborn stepping: An explanation for a "disappearing" reflex. *Developmental Psychology*. DOI [10.1037/0012-1649.18.5.760](https://doi.org/10.1037/0012-1649.18.5.760)
- Thelen, E., Fisher, D. M., & Ridley-Johnson, R. (1984). The relationship between physical growth and a newborn reflex. *Infant Behavior and Development*. DOI [10.1016/S0163-6383(84)80007-7](https://doi.org/10.1016/S0163-6383(84)80007-7)
- Thelen, E., Schöner, G., Scheier, C., & Smith, L. B. (2001). The dynamics of embodiment: A field theory of infant perseverative reaching. *Behavioral and Brain Sciences*. DOI [10.1017/S0140525X01003910](https://doi.org/10.1017/S0140525X01003910)
- Thelen, E., & Smith, L. B. (1994). *A Dynamic Systems Approach to the Development of Cognition and Action*. MIT Press.
- Wilson, H. R., & Cowan, J. D. (1973). A mathematical theory of the functional dynamics of cortical and thalamic nervous tissue. *Kybernetik*. DOI [10.1007/BF00288786](https://doi.org/10.1007/BF00288786)

[Research plan](./README.md) | [Theories](./theories.md) | [Research glossary](./research-glossary.md)
