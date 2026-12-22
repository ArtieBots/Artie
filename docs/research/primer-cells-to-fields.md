# From Cells to Fields: A Primer on Development for Artie

[Research plan](./README.md) | [Theories](./theories.md) | [Research glossary](./research-glossary.md)

## Why this document exists

In case you have an engineering background instead of a biology one, or if you just need a refresher, this document serves as a succinct (but hopefully still approachable) primer on the biology needed to understand current theories of human motor skill development.

## Overview

This document attempts to synthesize the following concepts into one coherent story for background reading:

1. **[Cells and tissues](#part-1-building-a-body-and-a-nervous-system).** How one fertilized cell becomes a body, and in particular a nervous system. This is the *M* (molecular) and *C* (cellular) end of the [levels of abstraction](./research-glossary.md#observables-and-level-of-abstraction).
2. **[Selection](#part-2-neuronal-group-selection).** The nervous system that Part 1 builds is overgrown, varied and partly random. NGST (Neuronal Group Selection Theory; Edelman, 1987, 1993; see [T-M3](./theories.md#t-m3-neuronal-group-selection-theory)) says that development from there on is mostly a matter of *selecting* from that variety. This is the *C* to *N* (neural systems) range.
3. **[Dynamics](#part-3-from-dynamic-systems-to-dynamic-fields).** Once there is a working nervous system, DST (Dynamic Systems Theory; Thelen & Smith, 1994; see [T-M2](./theories.md#t-m2-dynamic-systems-theory)) describes how behavior unfolds in time, with Dynamic Field Theory (DFT) being the concrete mechanism behind it, framed in terms of populations of neurons. This is the *N* to *B* (behavior) range.
4. **[Prediction](#part-4-reinforcement-from-sensorimotor-predictability).** RSP (Reinforcement from Sensorimotor Predictability; Ravid-Roth et al., 2025; see [T-M4](./theories.md#t-m4-reinforcement-from-sensorimotor-predictability)) proposes what makes an infant repeat a movement: that its sensory consequences were predictable. It is a candidate for the "value" that NGST leaves vague.
5. **[Putting the pieces together](#part-5-putting-the-pieces-together).** How the three theories fit together, and one way to build a mechanism that uses all of them.

Two ideas recur throughout and are worth noticing:

- **Attractors.** Stable states that a system returns to when disturbed.
- **Local excitation, lateral inhibition.** "Help your neighbors, suppress those farther away."

---

## Part 1: Building a body and a nervous system

### 1.1 The problem: no blueprint

A human starts as one cell, and about 38 weeks later is a newborn with some 10<sup>12</sup> cells (give or take an order of magnitude) and around 86 billion neurons. The genome holds roughly 20,000 protein-coding genes. Even if somehow one gene corresponded to one synapse, that is nowhere near enough information to say outright where each cell goes, let alone each of the 10<sup>14</sup> or so synapses of an adult brain.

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

Which type a cell becomes is decided by a **gene regulatory network**: genes whose products switch other genes on and off. A network like that has stable patterns of gene expression that it settles into and returns to when disturbed. Kauffman (1969) proposed that cell types *are* these stable patterns, and Huang et al. (2005) found evidence for it in blood cells: cells pushed toward one fate by different routes ended up in the same expression state. In the language of dynamic systems, cell types are **attractors** of the gene regulatory network's dynamics.

Waddington's famous metaphor, the **epigenetic landscape**, makes the same point: a ball (the cell) rolls down a landscape of branching valleys (the fates). Early on it can go any direction; once it is in a valley it is hard to push out. If this sounds eerily familiar, perhaps you are thinking of gradient descent - and that mindpicture is a useful one to hold onto.

### 1.3 Signals and patterns

Cells come together into **tissues**: contiguous blocks of mostly the same type of cell, interspersed with other (often supporting) types of cells, e.g., skin.

To go from one cell to a bunch of different types of tissues, we need two things to happen: cells need to change types (differentiate) and they need to move. Do cells move to the right place and then differentiate, or differentiate and then move? The answer is that both happen, but to get the full picture, you need three new terms: **specification** (a cell will become type X if left where it is, but can still be redirected), **determination** (it will become X even if moved somewhere else), and **differentiation** proper (it actually makes the proteins that define X, such as a muscle cell's contractile proteins). Most cells are *specified* where they already are, by the signals described below, and most movement in the early embryo is of whole sheets of cells folding and sliding together (as in gastrulation, 1.4), not of single cells crawling about. But some populations do crawl long distances on their own, usually after they are *determined* and before they finish *differentiating*. For example, the neural crest (1.5), the precursors of limb muscles, and the germ cells. Neurons are the clearest case of differentiating first: they stop dividing and become neurons, then migrate (Ayala, Shu & Tsai, 2007). They don't wait until they arrive to start maturing, though. A migrating cortical neuron grows its axon on the way, from the trailing end of the cell, and its leading process later becomes its main dendrite; though most dendritic branching happens only after it arrives (Lewis, Courchet & Polleux, 2013).

The signals that specify cells work in three main ways:

**Positional information and morphogens.** A **morphogen** is a signaling molecule released from a source, which spreads out so that its concentration falls with distance. Cells read the local concentration and respond with different genes at different thresholds: high concentration, fate A; medium, fate B; low, fate C. Wolpert (1969) called this **positional information** and illustrated it with the "French flag": a line of cells becomes blue, white, and red from one gradient and two thresholds. In the neural tube, Sonic hedgehog from the floor and BMP and Wnt proteins from the roof set up opposing gradients, and the cells between them become different kinds of neurons in stripes: motor neurons near the floor, sensory relay neurons near the roof.

![A falling morphogen gradient with two thresholds divides a line of cells into blue, white and red thirds](../assets/research/primer/french-flag.svg)

*The French flag model (schematic). Here you can see one signalling gradient and two thresholds gives rise to three cell fates.*

**Self-organized patterns.** Gradients need a source to already be in the right spot first. Turing (1952) showed that patterns can also arise from nothing but a uniform start. Take two chemicals that diffuse: an **activator** that makes more of itself and of the second chemical, and an **inhibitor** that suppresses the activator and diffuses faster. A small random bump of activator grows, but the inhibitor it makes spreads further and stops other bumps forming nearby. The result is regularly spaced spots or stripes. Gierer and Meinhardt (1972) put this in its general form: **local self-enhancement plus long-range inhibition** makes patterns.

![Animation of an activator-inhibitor system forming a pattern of stripes and spots from a nearly uniform start](../assets/research/primer/turing-pattern.gif)

*Simulated: an activator-inhibitor reaction-diffusion system (of the FitzHugh-Nagumo type), starting from an almost uniform state with a little random noise. The inhibitor diffuses about 18 times faster than the activator. Made-up parameters.*

**Induction and competence.** Much of development is one tissue telling another what to become (**induction**), which only works if the receiving tissue is in a state to respond (**competence**). Competence is often open only for a limited window of time.

### 1.4 From cells to tissues

In the first weeks after fertilization, the embryo goes from a ball of cells to a layered structure through **gastrulation**, which sets up three **germ layers**:

- **Ectoderm** (outer): skin and the whole nervous system.
- **Mesoderm** (middle): muscle, bone, heart, blood.
- **Endoderm** (inner): gut lining, lungs, and the glands that come from them.

![Four rows of schematics: cleavage from zygote to blastocyst; implantation, with the inner cell mass becoming a two-layer disc between the amniotic cavity and the yolk sac; gastrulation through the primitive streak, giving three layers; and neurulation and folding into a tube-shaped body](../assets/research/primer/zygote-to-embryo.svg)

*From zygote to embryo, weeks 1-4 (schematic; not to scale between panels, and the days are approximate (check against an embryology textbook)). The embryo itself comes from only a few cells of the inner cell mass. During week 2 it is a flat disc of two layers where two fluid-filled sacs touch, the amniotic cavity above and the yolk sac below; the rest of the ball becomes the placenta and membranes. In week 3, epiblast cells move through the primitive streak and become all three germ layers. In week 4, the neural plate rolls up into the neural tube along the top of the disc, while the whole disc curls under itself, closing the ectoderm around the outside of the body and pinching the endoderm off into the gut.*

![The three germ layers stacked as in the embryonic disc, with arrows to what each becomes](../assets/research/primer/germ-layers.svg)

*The three germ layers and what they become (schematic).*

Gastrulation also fixes the body's axes: head to tail (**anterior** to **posterior**; in the head and nervous system, usually **rostral** to **caudal**), back to belly (**dorsal** to **ventral**), and **left** to **right**. In adult human anatomy, where the body is described standing upright, head to tail is also called **superior** to **inferior**. Along the head-to-tail axis, the **Hox genes** give each segment of the body (and of the hindbrain and spinal cord) an identity.

Tissues are shaped by physical mechanics as well as by genes. Sheets of cells fold because cells on one side contract; tissues buckle and stretch because of the forces between them. The body's physical properties are part of what decides its form.

### 1.5 Building the nervous system

This is the part of developmental biology that matters most for this primer. The headline is that the nervous system is built by overproduction followed by elimination, and much of the elimination depends on activity, which is a core tenet of NGST.

**Neural induction (weeks 3-4 after fertilization).** Part of the ectoderm becomes the **neural plate**. It does this because signals from the underlying mesoderm *block* BMP, a protein that would otherwise make it into skin: being neural is therefore, in a sense, the default - if an ectoderm cell does not receive BMP, it simply becomes a part of the neural plate. This is the **default model** of neural induction, worked out mostly in frogs (Muñoz-Sanjuán & Brivanlou, 2002). It is now known to be incomplete: in birds and mammals, blocking BMP is needed but is not enough on its own, and other signals, such as FGF, also take part (Stern, 2005).

![A row of ectoderm cells over the organizer: cells where BMP is blocked become neural plate, the rest become skin](../assets/research/primer/neural-induction.svg)

*Neural induction in the default model (schematic).*

**Neurulation.** The neural plate folds into the **neural tube**, which closes at about day 28 after fertilization. By the end of the fourth week, the front end has swollen into three **primary brain vesicles**: the forebrain (prosencephalon), the midbrain (mesencephalon) and the hindbrain (rhombencephalon). By about the seventh week, the forebrain and hindbrain have each divided again, giving five secondary vesicles (Stiles & Jernigan, 2010), which become the main parts of the adult brain. The rest of the tube becomes the spinal cord. Cells at the edges of the folds, the **neural crest**, migrate away and become the peripheral nervous system, among other things. A failure of the tube to close is the cause of spina bifida.

![Four cross-sections: a flat neural plate, folds rising, folds meeting, and a closed tube with neural crest cells leaving](../assets/research/primer/neurulation.svg)

*Neurulation in cross-section (schematic).*

**Patterning.** The gradients described in 1.3 divide the tube into regions along both axes. The hindbrain, which is divided into segments called **rhombomeres**, will hold the circuits for breathing, sucking and swallowing that Artie project [P1](./projects/P1-oral-cavity.md) is concerned with. To at least a reasonable approximation, the motor neurons for the jaw (cranial nerve V, the trigeminal) come from rhombomeres 2 and 3, those for the face and lips (VII, the facial) from rhombomere 4, and those for the tongue (XII, the hypoglossal) from the back of the hindbrain, near the network that generates the breathing rhythm.

![A cross-section of the neural tube with opposing Shh and BMP/Wnt gradients and stripes of neuron types, and a side view of the brain vesicles and the hindbrain's rhombomeres](../assets/research/primer/neural-tube-patterning.svg)

*Patterning the neural tube (schematic). The positions of the feeding motor neurons are approximate.*

**Neurogenesis (roughly weeks 7-26 after fertilization for the cortex) and migration.** Stem cells lining the neural tube divide to make neurons (for the dates: Silbereis et al., 2016; Malik et al., 2013). In the cortex, these stem cells are the **radial glia** themselves: long cells that span the whole wall of the tube, from the inner surface to the outer one. About 80-90% of cortical neurons (the excitatory projection neurons) then climb along the fibers of the radial glia to their final position. And yes, they literally climb. Most of the inhibitory interneurons take a different route: they are born in the floor of the forebrain (the ganglionic eminences) and migrate sideways into the cortex, which is called **tangential migration**. The cortex is built inside-out: the earliest-born neurons form the deepest layer, and later ones pass them to form the layers above. Rakic's (1988) "protomap" idea is that the stem cells already carry some information about which cortical area their neurons will belong to; input from the thalamus then refines it. Later work supports a combination of the two. Work by O'Leary, Chou & Sahara (2007) and Nowakowski et al. (2017) shows that the initial wiring of the cortex is not uniformly random: there is a genetic prepattern, which gives NGST's selection something to work on (Part 2).



![Top row: a side view of the fetal head showing where the forebrain is cut; the early forebrain as a thin-walled tube; and the later forebrain, with two fluid-filled ventricles inside a thickened wall. Bottom row: a close-up of the wall, with neurons climbing radial glial fibers from the ventricle to the outer surface; and the cortex filling from the deep layers up](../assets/research/primer/neuronal-migration.svg)

*Where neurons are born and where they climb (schematic; not to scale). Week 13 after fertilization is a representative choice rather than a milestone: by then the two hemispheres have been separating for about five weeks, and cortical neurons are still being made (Stiles & Jernigan, 2010). The hollow of the neural tube never goes away: it becomes the brain's fluid-filled ventricles. Neurons are born along the inner surface of the wall, next to the fluid, and "up" means outward, through the thickness of the wall, to just beneath the outer surface of the brain. The wall itself becomes the cortex and the white matter under it.*

A migrating neuron moves by repeating three steps. First it extends a **leading process** in the direction of travel, tipped by a growth cone that explores its surroundings. Next its nucleus moves forward into the leading process (**nucleokinesis**). Finally the trailing process at the back retracts. All three steps are driven by the cell's internal skeleton. **Actin** filaments drive the exploring growth cone at the front. In nucleokinesis, the **centrosome**, the cell's hub for organizing **microtubules**, moves into the leading process first. Microtubules reaching back from it wrap the nucleus in a cage and pull it forward, a link kept intact by the motor protein dynein and its partners Lis1 and Ndel1. Contraction of actin and myosin behind the nucleus helps push it forward and frees the rear of the cell. Near the end of the journey, many neurons switch modes: they anchor the tip of the leading process at the outer surface of the brain and pull themselves up by shortening it (**somal translocation**) (Ayala, Shu & Tsai, 2007).

![One migrating neuron on a radial glial fiber, drawn three times. Step 1: the leading process extends while the nucleus stays put. Step 2: the centrosome moves up and the nucleus follows, pulled by microtubules and squeezed from behind by actin and myosin. Step 3: the trailing process retracts](../assets/research/primer/neuron-motility.svg)

*The three steps of neuron motility (schematic; not to scale). The dashed lines mark the height of the nucleus before and after one cycle, and the dotted outlines show where each part was before it moved.*

**Axon guidance.** Each neuron sends out an axon, led by a **growth cone** that senses molecular cues and steers toward attractive ones (such as netrin) and away from repulsive ones (such as Slit and ephrins). The growth cone uses the same machinery as a migrating neuron (actin-driven protrusions, called filopodia and lamellipodia, with microtubules behind them), except that the axon grows out behind the growth cone instead of the cell body following it. The axon grows by a push and a pull: microtubules polymerizing in the shaft push from behind, and actin at the front pulls. The two jobs are not equal, though: disrupting actin mostly makes axons lose their way, while disrupting microtubules stops them growing (Lewis, Courchet & Polleux, 2013). Sperry's (1963) **chemoaffinity** hypothesis was that molecular labels set up connections precisely. It is partly right: molecular cues get axons to the right region and roughly the right place, but the fine detail is not specified this way.

**Overproduction and death.** Many populations of neurons are made in excess, and about half of them die (Oppenheim, 1991). Which ones survive depends on competition for **neurotrophic factors**, such as nerve growth factor (Levi-Montalcini, 1987), released in limited amounts by their **targets**: the cells their axons connect to. For a motor neuron, the target is a muscle; for a sensory or autonomic neuron, it is the skin or an organ; for a neuron in the brain or spinal cord, it is other neurons. Neurons that connect well get enough and survive; the rest do not. The classic evidence comes from the peripheral nervous system. In the brain and spinal cord, the picture is different: no single growth factor seems to be essential for most neurons, and activity and input from other neurons matter more. Cutting off a neuron's inputs makes it more likely to die, and so does blocking the main excitatory signal in the developing brain. Not all of this death is competitive, though: many of the cortex's inhibitory interneurons die on what looks like an internal schedule, whatever their surroundings (Dekkers, Nikoletopoulou & Barde, 2013).

**Synapse formation and elimination.** Connections are also overproduced. In human auditory cortex, for example, synapse density peaks at about 3 months after birth, and in the prefrontal cortex not until after 15 months; synapses are then eliminated through childhood, until about age 12 in auditory cortex and into mid-adolescence in prefrontal cortex (Huttenlocher & Dabholkar, 1997). In muscle, each muscle fiber starts out innervated by several motor neurons and ends up with only one (Lichtman & Colman, 2000). Changeux and Danchin (1976) proposed that synapses are **selectively stabilized**: they are made in excess, and the ones that are used are kept. The same happens one level up, with whole axon branches. When an axon reaches its target area, it sprouts many branches, and the branches that form synapses are less likely to be retracted compared to the ones that fail to form synapses. Branching needs activity: silencing a neuron reduces how much its axon branches. In at least one case the effect is competitive: a silenced axon will branch normally again if its neighbors are silenced too. Some pruning is large-scale. Deep-layer neurons (layer V) in both visual and motor cortex at first send branches to the spinal cord and to visual targets in the midbrain; later, visual-cortex neurons prune the whole branch to the spinal cord, and motor-cortex neurons prune the branch to the visual targets (Lewis, Courchet & Polleux, 2013).

![Three examples of pruning, each shown before and after, with a labeled neuron for reference. A: an axon sprouts many branches in its target area, and the branches without synapses retract. B: two muscle fibers each start with synapses from two motor neurons, and end with one each. C: deep-layer neurons in visual and motor cortex both send branches to the midbrain and the spinal cord; visual-cortex neurons keep the midbrain branch and motor-cortex neurons keep the spinal-cord branch](../assets/research/primer/synapse-pruning.svg)

*Connections are made in excess and then pruned, at three scales (schematic; not to scale). A synapse is where a branch of one neuron's axon touches another cell. In A, a branch that forms synapses is less likely to retract; in B, a motor neuron that loses one fiber keeps others; in C, whole branches are removed (Lichtman & Colman, 2000; Lewis, Courchet & Polleux, 2013).*

**Activity before function.** The developing nervous system is active before it has anything to sense. Long before the eyes open, waves of spontaneous activity sweep across the retina, and these waves are used to sort out the connections from the two eyes (Katz & Shatz, 1996; Blankenship & Feller, 2009). The rule is roughly Hebb's: **cells that fire together wire together**. In the motor system, the spontaneous movements of the fetus produce sensory feedback that does the same job (see 2.3). This is the crucial step that ties the "hard-wired" first stage of development to the "learned" stage after it: from very early on, *the wiring is shaped by the activity it produces*.

**Critical periods.** Some of this activity-dependent wiring can happen only in a specific time window. Wiesel and Hubel (1963) showed that closing one eye of a kitten during a window early in life permanently takes over that eye's share of the visual cortex, while doing it in an adult cat has little effect. The opening and closing of these windows is itself regulated, partly by the maturation of inhibitory neurons (Hensch, 2005).

**Myelination.** Axons are wrapped in myelin, which makes them conduct faster. Wrapping begins before birth: in the brainstem it is already at its fastest at birth. It then spreads roughly from back to front, so sensory, motor and visual cortex are largely done by age 1, while frontal and temporal cortex take longer (Deoni et al., 2015). Across the brain there are two growth spurts: a rapid one in infancy, and a second that peaks between early adolescence and the late 20s, latest in the frontal lobe (Ahmad et al., 2026). Speed of conduction is one of the bodily "parameters" that changes with age.

#### A rough timeline

Ages are in weeks after fertilization, as in the rest of this primer. Obstetric and preterm-infant studies usually count from the first day of the last menstrual period instead (gestational or postmenstrual age), which adds about two weeks, so their ages have been converted here: a baby born at term is about 38 weeks after fertilization, or "40 weeks" in obstetric terms. Values are approximate.

| Weeks after fertilization | Nervous system | First behavior | Sources |
|---|---|---|---|
| about 4 | Neural tube closes (about day 28); the three primary brain vesicles form | - | Greene & Copp (2014) |
| 5-6 | Circuits in the spinal cord and brainstem are thought to drive the first movements | First movements, "just discernible" (about 5.5 weeks) | de Vries et al. (1982); Lüchinger et al. (2008) |
| 6-8 | Cortical neurogenesis under way | **General movements** begin ([F-M1](../requirements/research/motor.md#f-m1-fetal-general-movements)) | de Vries et al. (1982); Silbereis et al. (2016) |
| 8-12 | Brainstem circuits mature | Breathing movements and hand-to-face contact (about 8 weeks; a later study saw breathing movements from about 6 weeks), then sucking and swallowing (about 10.5 weeks) | de Vries et al. (1982); Lüchinger et al. (2008) |
| 17 | - | First responses to sound, to a 500 Hz tone | Hepper & Shahidullah (1994) |
| 22-26 | Thalamic axons reach the cortex at about 22 weeks and connect first to the subplate beneath it, then about 4 weeks later to the cortex itself (see below) | - | Stiles & Jernigan (2010); Kostović & Judaš (2010) |
| by 27 | Synapse formation in the cortex has already begun | - | Huttenlocher & Dabholkar (1997) |
| 30-34 | - | Sucking, swallowing and breathing become coordinated enough to feed ([F-M2](../requirements/research/motor.md#f-m2-breathing-sucking-and-swallowing)); sucking and swallowing begin their adaptive phase shortly before term (2.3). Responses to sound have matured: the whole frequency range of tones tested by 33 weeks | Gewolb & Vice (2006), via F-M2; Hadders-Algra (2018); Hepper & Shahidullah (1994) |
| 38 (term) | Synapse density still rising; myelination in progress | Newborn repertoire | Huttenlocher & Dabholkar (1997) |
| 44-58 (about 6-20 weeks after term) | - | "Fidgety" general movements replace "writhing" ones, and dominate at 3-5 months | Prechtl et al. (1997); Einspieler & Prechtl (2005) |

"Thalamic axons reach the cortex" means that the axons of neurons in the **thalamus**, the relay station that carries signals from every sense except smell up to the cortex, physically grow into it. They arrive first in a temporary layer beneath the cortex, the **subplate**, and wait there for some weeks before growing into the cortex itself, in the late fetal and preterm period (Kostović & Judaš, 2010). Until they do, signals from the senses cannot reach the cortex. The terms "writhing" and "fidgety" for the two kinds of general movements are Prechtl's.

---

## Part 2: Neuronal Group Selection

### 2.1 Edelman's theory

Gerald Edelman (who won a Nobel Prize for work on antibodies) proposed that the brain works like the immune system: not by being *instructed* by the world, but by *selecting* from variety it already has. The immune system makes a vast range of antibodies in advance, and the ones that fit an invader are multiplied. Edelman's **Neuronal Group Selection Theory** (NGST, also called **Neural Darwinism**) applies the same logic to neurons (Edelman, 1987, 1993).

NGST has three parts:

1. **Developmental selection** builds the **primary repertoire**: the collection of neuronal groups, with all their variation, that a brain region has *before* experience has had a say. It is anatomy: which neurons exist, and how they are wired. The processes of Part 1.5 (migration, guidance, cell death, synapse formation) are partly random (due to genetic and environmental factors), so every brain, even those of identical twins, starts out wired differently. The result is a large, varied population of **neuronal groups**: sets of tens to thousands of strongly connected neurons that tend to fire together. A neuronal group is defined by function, not anatomy, which is what sets it apart from a **ganglion**. A ganglion is a cluster of neuron cell bodies that you can *see*, with a definite boundary, usually outside the brain and spinal cord (the "basal ganglia", deep in the brain, are an exception kept for historical reasons). A *neuronal group* on the other hand, has no boundary you could see under a microscope. Edelman held that groups' boundaries shift as they compete for neurons. So the term is loose, which is one of NGST's standing criticisms (2.5).
2. **Experiential selection** builds the **secondary repertoire**: the working circuits that result once experience has strengthened some connections within the primary repertoire and weakened others. It mostly changes the *strengths* of synapses that already exist, rather than the anatomy. As the animal behaves, synapses between groups that contribute to useful behavior are strengthened and others are weakened. What counts as useful is decided by **value systems**: diffuse projections (such as the dopamine and noradrenaline systems) that signal, in effect, "that was good" to large parts of the brain (Friston et al., 1994). A coarse broadcast of a value signal like this can still produce specific learning, because of how it combines with local activity: a synapse changes only if the neurons on both sides of it have been active recently *and* the value signal arrives. The co-activity marks which synapses were involved; the value signal says whether to keep the change. This is now called a **three-factor learning rule**, and there is good experimental evidence for it, with the recent co-activity held at each synapse as a short-lived chemical tag, an **eligibility trace**, until the value signal arrives (Gerstner et al., 2018). Dopamine's signal is also more specific than "that was good": it reports a **reward prediction error**, the difference between what was expected and what happened (Schultz, Dayan & Montague, 1997). And in Edelman's use, "value" is wider than reward: it includes everything evolution has built in about what matters, such as which stimuli are innately preferred and which feature detectors exist at all. What NGST does not say is what the value systems respond to in a particular case: what counts as success when a newborn sucks, for example (2.5, and Part 4).
3. **Reentry** is Edelman's name for the massive, two-way connections between brain areas, and the ongoing signaling along them. Many areas map the same world in different ways. In vision, for example, one area responds mainly to color, another to motion, another to shape. When you see a red ball roll left, no single place in the brain combines "red", "round" and "rolling left". Instead, the areas are wired to each other in both directions by many parallel fibers, and as they signal back and forth, the groups in each area that respond to the same object come to fire together in time, while groups responding to other things don't. That synchrony is what binds the features into one object (Tononi, Sporns & Edelman, 1992). Reentry is not feedback in the engineering sense: there is no error signal and no single loop, but many parallel exchanges going on at once. In development, reentry is how maps of the same thing in different senses (the hand as felt and the hand as seen) come to be linked.

Two consequences are central. First, **degeneracy**: many different groups can produce the same output, so there is no one correct wiring, and a brain can lose parts and still work. Second, development is **population thinking**: it is about how a population of variants changes under selection.

### 2.2 How NGST follows from Part 1

Edelman's formuation of NGST is close to a direct reading of developmental biology findings:

| Part 1 fact | NGST concept |
|---|---|
| Wiring is under-specified by genes and partly stochastic | Variation in the primary repertoire |
| Neurons and synapses are overproduced | The repertoire is larger than the final system needs |
| Survival depends on competition for trophic factors and on activity | Primary selection |
| Activity-dependent stabilization of synapses (Changeux & Danchin) | Experiential selection |
| Neuromodulator systems develop early and project diffusely | Value systems |

The difference is one of timescale and level. Cell death and synapse elimination are selection of *cells and synapses* (level *C*). Synapse elimination is the stronger example: blocking cell death often has surprisingly mild effects, which suggests that its main job is to trim the nervous system to a size that is minimal but sufficient (Dekkers, Nikoletopoulou & Barde, 2013). NGST extends the idea to *groups of cells* and further to the behavior they produce (levels *N* and *B*).

### 2.3 Hadders-Algra's NGST of motor development

Mijna Hadders-Algra (2000, 2010, 2018) turned Edelman's general theory into a specific account of how *movement* develops, built largely on decades of studying **general movements** (GMs): the spontaneous, whole-body movements of the fetus and young infant, which Prechtl and colleagues made into a clinical tool (Einspieler & Prechtl, 2005).

Her account has two phases, which happen at different ages for different functions:

1. **Primary variability.** At first, the motor system explores. Movements are highly varied, but the variation is not adapted to the situation: the infant tries everything, whatever the context. Fetal and early infant GMs are the clearest example. The nervous system's own activity generates this variation (spinal and brainstem networks are enough to produce it), and the sensory feedback from it is used, but mainly to sculpt the developing nervous system, rather than to adapt the movement under way (Hadders-Algra, 2018). Animal work shows what that can look like: in newborn rats, the feedback from spontaneous muscle twitches during sleep tunes the spinal reflex circuits to the body they belong to (Petersson et al., 2003; Blumberg, Marques & Iida, 2013). The feedback is used offline, to build and calibrate the circuitry, and not online, to steer the current movement.
2. **Secondary (adaptive) variability.** After a transition, which happens at a different age for each function, the infant starts using feedback to select the movements that work in the current situation. By "function", Hadders-Algra means a broad area of motor behavior: sucking and swallowing; gross motor skills, such as sitting and walking; fine motor skills, such as reaching and grasping; and speech. For sucking and swallowing, the transition comes shortly before term; for speech and gross and fine motor skills, from about 3-4 months after term (Hadders-Algra, 2018). The repertoire stays varied, but the variation is now *adaptive*: the infant can choose the best strategy for the task, and has others to fall back on. For postural control, for example, the infant first produces all the direction-specific postural adjustments at once, and only later picks the right one for a given perturbation ([F-M9](../requirements/research/motor.md#f-m9-sitting-posture-under-perturbation)).

The title of her 2018 review sums up the arc: development goes "from variation to the ability to vary and adapt".

A distinctive and clinically important claim is that **too little variability is a sign of damage**. Infants with brain lesions often show stereotyped GMs ("cramped-synchronized" movements, or the absence of fidgety movements), which predict cerebral palsy well (Einspieler & Prechtl, 2005). In NGST terms, the lesion has shrunk the primary repertoire, so there is less to select from.

### 2.4 Selection in a working system

Edelman's group built simulated and robotic models (the "Darwin" series) to show selection working. The one closest to Artie's concerns is Sporns and Edelman (1993), *Solving Bernstein's problem*. Bernstein's problem is that a body has far more degrees of freedom (joints, muscles, motor units) than any task requires, so something has to decide how to use them. Sporns and Edelman's answer is to start with a varied repertoire of movements, let a value signal pick out those that achieve a goal, and let synaptic change make the chosen ones more likely. Coordination then emerges by selection, naturally.

### 2.5 What NGST leaves open

NGST says a lot about **which** circuits survive, and why there is variety to choose from. It says much less about:

- **What a "neuronal group" is**, precisely. The definition is functional and loose.
- **What the value systems compute**, and what counts as success for a newborn. RSP's answer, sensorimotor predictability, is one candidate: see [Part 4](#part-4-reinforcement-from-sensorimotor-predictability).
- **How behavior unfolds moment to moment.** A repertoire is a set of possibilities. Selection changes which ones are likely. But the process of selecting a candidate circuit from the repertoire is not enough, when coupled to a body and a world, to explain a particular movement at a particular time, or why that movement is stable, in all its finer details.

That last gap is the handover to Part 3. Selection operates on the **structure** of the system (which connections exist and how strong they are), on a slow timescale. Dynamics describe what that structure **does**, on a fast timescale. A complete account needs both, and the next part describes the dynamics.

---

## Part 3: From dynamic systems to dynamic fields

### 3.1 Dynamic Systems Theory in brief

DST is a set of ideas from mathematics and physics, applied to development mainly by Esther Thelen, Linda Smith, Scott Kelso and Gregor Schöner (Thelen & Smith, 1994; Smith & Thelen, 2003; Spencer et al., 2011). The mathematics is the theory of dynamical systems in general, and in particular the study of **self-organization** in systems far from equilibrium: Haken's **synergetics**, which reached motor development through Kelso's work on coordination (Haken, Kelso & Bunz, 1985). Chaos theory was fashionable when DST was taking shape, but chaos plays little part in it: developmental DST is mostly about stability, attractors, and the transitions between them.

#### The vocabulary

From that background, you'll need a few concepts:

- **State** and **dynamics.** The *state* is a set of numbers describing the system at a specific time. The *dynamics* are the rules for how the state changes, written as a rate of change that depends on the current state:

  $\dot{x} = f(x)$

  where $\dot{x}$ is the derivative of $x$ with respect to time, which you may know better in Leibniz's notation, $\frac{dx}{dt}$. The dot is Newton's notation, and dynamics texts favor it because it is compact and the derivative is almost always with respect to time.
- **Attractor.** An *attractor* is a state the system moves toward and returns to after a small disturbance. A **fixed point** attractor is a resting state; a **limit cycle** is a stable rhythm, such as a steady suck rhythm or a stable walking gait. **Stability** is how strongly the system returns: a deep valley in Waddington's landscape, rather than a shallow one.
- **Collective variable** (or **order parameter**). A single variable that captures the coordination of many parts. The classic example is the relative phase between two rhythmically moving fingers (see the HKB model below).
- **Control parameter.** A *control parameter* is something that changes the dynamics of the system without specifying the outcome, such as how fast the fingers are moving, the weight of an infant's legs, or the flow rate of a nipple. "Without specifying the outcome" means that it does not say which state the system ends up in. It changes the landscape (how many valleys there are, where they are, and how deep), and the system's own dynamics then settle it into one of the valleys. Moving the fingers faster, for example, does not tell them to move in phase; it flattens the anti-phase valley until there is none (see the HKB model below). A control parameter is usually a different kind of quantity from the pattern it changes: a frequency is not a phase.
- **Bifurcation** (or **phase transition**). A qualitative change in which attractor states the system exhibits as a control parameter changes smoothly: one attractor disappears, or splits into two. Near a bifurcation, stability falls, so the system becomes **more variable** and slower to recover from disturbances. These are the measurable signs that a transition is coming. This follows from the mathematics: near most bifurcations, the force pulling the system back to its attractor weakens towards zero, so the system takes longer and longer to recover from a disturbance (**critical slowing down**), and the same noise pushes it further from the attractor (**critical fluctuations**). Both have been measured in finger coordination just before the switch (Kelso, Scholz & Schöner, 1986; Scholz, Kelso & Schöner, 1987), and both are used as early warnings of sudden transitions in systems as different as lakes, the climate, and financial markets (Scheffer et al., 2009).

For an everyday example of a bifurcation, think of pushing the two ends of a plastic ruler towards each other. Pushed lightly, it stays straight. Past a critical force, it suddenly bows, either to the left or to the right. The force is the control parameter: "straight" stops being an attractor, and two new ones, "bent left" and "bent right", appear. This is a *pitchfork bifurcation*, named for the shape of its diagram (below). Gait is another: walk faster and faster on a treadmill and at some speed you break into a run, and horses switch between walk, trot, and gallop the same way (Hoyt & Taylor, 1981).

![Three potential landscapes for a ruler pushed lightly, near the critical force, and hard, and the pitchfork bifurcation diagram](../assets/research/primer/pitchfork.svg)

*A pitchfork bifurcation (schematic). The ball marks the system's resting state, which sits at the bottom of a valley.*

#### How the pieces fit together

The vocabulary above describes any dynamical system. What makes DST a theory of *development* is a handful of claims about how to apply it to infants (Thelen & Smith, 1994; Smith & Thelen, 2003):

1. **A behavior is a stable pattern of the whole system, not an output of the brain.** Stepping, reaching, or sucking is an attractor of a system that includes the nervous system, the muscles, the mass and stiffness of the limbs, gravity, and the task at hand (the floor, a toy, a nipple). No single component contains the behavior, or a program for it. This is what DST means by **soft assembly**: the behavior is put together, each time, from whatever is available. Change any component enough, and the pattern can change.
2. **A skill is a landscape, and behavior is the ball rolling on it.** At any moment, the infant's behavior is at some point in a space of possible states, moving downhill towards an attractor. A well-learned skill is a deep valley: the behavior is consistent, and recovers quickly when disturbed. A new or fragile skill is a shallow one: the behavior is variable, and easily knocked off course. This is Waddington's picture from 1.2, applied to behavior instead of cell fate.
3. **Development is the landscape changing shape.** As the body grows, the nervous system matures and the infant acts, control parameters drift, and the valleys deepen, flatten, appear and disappear. Most of the time the change is gradual. At bifurcations, it is sudden, and a new behavior appears, or an old one disappears, without anything new being added.
4. **Variability is information.** Because stability falls near a bifurcation, a rise in variability signals that a transition is near. That makes variability in a motor skill something of interest to measure, not noise to average away. It also gives DST its method: find a collective variable for the behavior; find its stable states and how variable they are; disturb the system (with a perturbation, an added weight, a treadmill) and see how it recovers; and look for the control parameter that brings on a transition (Thelen & Ulrich, 1991).
5. **Multiple timescales.** The same principles apply to fast change (a single reach), slower change (learning over a session), and slowest change (development over months), and the timescales are linked: what happens in each reach changes the landscape for the next.

Put together, DST's answer to "why does a new behavior appear at this age?" is never "because a program switched on". It is "because these components, at this size and strength, in this context, now have a stable pattern that they did not have before".

> I have found personally, that a useful way of framing DST (especially the strongest versions of it, held by Thelen and Smith, for example) is to consider this: Thelen and Smith would probably claim that learning to play tennis is no different in mechanism from learning to walk. It is (according to them) literally the same mechanism. Why walking appears universally (among typically developed infants) is because all healthy term infants are born with two legs, in Earth's gravitational field, and experience a great deal of flat spaces. The infant is motivated to get from point A to point B, and the optimal mechanism for that is walking, but with local optima (crawling, scooting) typically found along the way. Tennis on the other hand, doesn't solve a universal desire, and so it isn't universally learned.

#### Two classic results

DST pioneers have had quite a successful run of experimental findings. Here we will discuss just two of them.

**The HKB model.** Kelso found that people who wiggle their index fingers in "anti-phase" (one left while the other goes right) switch spontaneously to "in-phase" (both left together) when they speed up, but not the other way round. Haken, Kelso and Bunz (1985) wrote down a dynamics equation for the relative phase $\phi$ that reproduces this:

$\dot{\phi} = -a\sin\phi - 2b\sin 2\phi$

The ratio $b/a$ falls as movement frequency rises; below a critical value ($b/a = 1/4$), the anti-phase attractor disappears, and the system has to move to the in-phase one. The model also predicted that variability in relative phase would rise just before the switch, and it does (Kelso, Scholz & Schöner, 1986; Schöner & Kelso, 1988).

![HKB potential landscapes for falling b/a, and a simulated relative phase trace switching from anti-phase to in-phase](../assets/research/primer/hkb.svg)

*The HKB model. (a) The landscape $V(\phi) = -a\cos\phi - b\cos 2\phi$, whose downhill slope is the equation above, for four values of $b/a$. (b) A simulation of the equation with noise, as $b/a$ falls steadily; with noise, the switch can come a little before the anti-phase valley vanishes completely. Computed from the model with made-up parameters, not data.*

Perhaps the most famous example of framing development in DST terms comes from newborn stepping: held upright with their feet on a surface, newborn infants make stepping movements, which disappear at about two months and return just before walking emerges. The traditional explanation was that the newborns were simply walking using some sort of pre-programmed reflex (from a **central pattern generator** or **CPG**) and that as the cortex matures, it suppresses this reflex (and then later has to work out the proper way to do it from scratch). Thelen and Fisher (1982) showed that the infants who stopped stepping soonest were those whose legs had gained the most fat, and Thelen et al. (1984) showed that putting the legs in water *brings stepping back*, while adding weights makes it disappear. Held over a moving treadmill, infants who no longer step on the floor step again, with the legs alternating (Thelen & Ulrich, 1991). Therefore, in this framing, leg mass is a control parameter and the "lost" behavior was the body putting fat on faster than its muscle development could keep up with, not the brain changing ([F-M10](../requirements/research/motor.md#f-m10-newborn-stepping)).

### 3.2 What DST needs that it doesn't have

DST is a framework for describing change, which can be applied to almost anything. This makes it hard to pin down and falsify, as [theories.md](./theories.md#comparing-dst-ngst-and-rsp) notes. And the early DST work mostly picked collective variables from behavior (relative phase, step rate) and left the nervous system out. That leaves two problems:

1. **Where are the dynamics?** If behavior has attractors, something physical must be their cause. Some behaviors can be replicated in model systems without even requiring a nervous system: for example, a slinky can "walk" down a staircase, and McGeer's (1990) "passive dynamic walker", a robot with no motors and no controller at all, walks down a gentle ramp with a stable gait powered only by gravity (Collins et al., 2005, built powered robots on the same principle). For behavior that is coupled tightly to the body (finger wagging, stepping), that means we may not even need to invoke neurons. But for more complicated behaviors that depend on sensory input, for example, the attractors have to be the result of populations of neurons.
2. **What about representation?** Infants remember where a toy was hidden, choose between two targets, and learn preferences - that is, they *represent* the world in their mind. Classic DST avoided talk of representation. But a theory of cognitive development needs either this concept or something that does its job: a state that stands for "the toy is on the left", which is stable, and can persist after the toy has gone.

The answer is in something called Dynamic Field Theory, which answers both points by moving the dynamics into populations of neurons, while keeping every concept from DST. In this way, DFT is the mechanistic explanation for the DST framework, when applied to a nervous system.

### 3.3 Dynamic Field Theory

**From neurons to fields.** A single neuron is noisy and its firing is somewhat ambiguous. In almost all cases, what reliably predicts behavior is the activity of a *population* of neurons: for example, a population of motor cortex neurons, each tuned to a preferred direction, jointly predicts the direction of an upcoming reach (Georgopoulos et al., 1986). DFT takes this population view as its starting point. Instead of modeling individual neurons, it describes: **activation** $u(x,t)$ over a **feature dimension** $x$: reach direction, location in the visual field, the frequency of a sound, the pressure in the oral cavity, etc. Activation at each value of $x$ stands for how strongly the population is "voting" for that value right now. Such distributions can be estimated from recordings of real neurons (Jancke et al., 1999).

![Tuning curves of simulated neurons, their firing rates for one planned reach, and the population activation over reach direction with a peak at the planned direction](../assets/research/primer/population-to-field.svg)

*From neurons to a field (simulated neurons, made-up numbers). Each neuron's firing rate is spread over the feature dimension according to its tuning, and the sum is the population's activation. The method is like the one Erlhagen and colleagues used on real recordings.*

The equation for a field, from Amari (1977) and closely related to Wilson and Cowan (1973), is:

$$
\tau \dot{u}(x,t) = -u(x,t) + h + s(x,t) + \int w(x - x')\,\sigma\big(u(x',t)\big)\,dx' + \text{noise}
$$

![The field equation with each term in a colored box and labeled](../assets/research/primer/field-equation.svg)

Term by term:

- $\tau$ is a **time constant**, with units of time: it sets how quickly the field responds (typically tens of milliseconds for neural populations). Since $\dot{u}$ has units of activation per unit of time, multiplying it by $\tau$ gets the left-hand side into units of activation, like the right-hand side.
- $-u(x,t)$ makes activation **relax** toward a resting value. Without the other terms (no input, no interaction, no noise), the equation becomes $\tau\dot{u} = -u + h$, a first-order linear differential equation whose solution is $u(t) = h + (u_0 - h)\,e^{-t/\tau}$. Whatever the starting activation $u_0$, the activation decays exponentially to the resting level $h$, closing 63% of the remaining gap every $\tau$:

  ![Several activation traces, starting above and below the resting level, all relaxing exponentially to it](../assets/research/primer/relaxation.svg)
- $h$ is the **resting level**, a negative number, so that with no input the field is below threshold and inactive. The **threshold** is the activation at which the sigmoid $\sigma$ switches from "off" to "on", by convention at $u = 0$. A negative $h$ therefore means that, at rest, the field is off everywhere.
- $s(x,t)$ is **input**, from the senses or from other fields.
- $\sigma(u)$ is a **sigmoid** function, usually $\sigma(u) = 1/(1+e^{-\beta u})$: close to 0 when activation is below threshold, and close to 1 above it, with $\beta$ setting how sharp the switch is. It is the field's output: sites below threshold contribute almost nothing to the integral, so only sites above threshold affect the rest of the field (or other fields).
- $w(x-x')$ is the **interaction kernel**, and it is the heart of DFT. It is **local excitation and lateral inhibition**: positive for nearby values of $x$ (sites that encode similar values excite each other) and negative for distant ones (sites that encode different values inhibit each other). A common form is a difference of two Gaussians, wide inhibition subtracted from narrow excitation, sometimes plus inhibition across the whole field.

![The sigmoid for three steepnesses, and a Mexican-hat interaction kernel](../assets/research/primer/sigmoid-kernel.svg)

*The sigmoid and the kernel (made-up values).*

> Something that helps me understand this equation: x is NOT a physical dimension like in normal field equations. It is a feature space. In this case, we have shown a one dimensional space (so x is a real number; in practice it is often bounded, or circular, as for a direction). But in general, it is a vector of features. In this way, the field equation is not emerging as an integral equation over the membrane potentials of a neural network, or rather, not directly.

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

**Memory traces: learning on a slower timescale.** Each field can have a **memory trace** $u_l(x,t)$ that slowly builds up wherever the field has had peaks, and slowly decays elsewhere:

$$
\tau_l \dot{u}_l(x,t) = \lambda_{\text{build}}\big(-u_l(x,t) + \sigma(u(x,t))\big)\,\sigma(u(x,t)) \;-\; \lambda_{\text{decay}}\,u_l(x,t)\,\big(1 - \sigma(u(x,t))\big), \qquad \tau_l \gg \tau
$$

Here $\sigma(u)$ is the field's output again, not the kernel: close to 1 where the field has a peak, and close to 0 elsewhere. So the equation has two halves. Where there is a peak, the first term applies, and the trace grows towards 1 at a rate set by $\lambda_{\text{build}}$. Where there is no peak, the second term applies, and the trace decays towards 0 at a rate set by $\lambda_{\text{decay}}$. Both $\lambda$ s are rate constants. Because $\tau_l$ is much larger than $\tau$, the trace *changes* slowly: it hardly moves during a single decision, but builds up over many of them. Its *effect* on the field need not be small, though. It enters the field equation as an extra input, $c_l\,u_l(x,t)$, with a strength $c_l$ that can be large. (This form follows Schöner & Spencer, 2016, but is not necessarily exactly what they wrote down.)

The trace is fed back into the field as extra input, so that places where peaks formed before are easier to activate again. This is a form of Hebbian learning, and it is where a field's history (and so development) lives: the fast dynamics make decisions; the slow trace accumulates them.

**Building architectures.** Real tasks use many fields coupled together: fields of two or more dimensions (such as location by color), fields that project into each other, and zero-dimensional fields, called **nodes**, that act as switches for behaviors and their completion. These have been used to control robots (Schöner et al., 1995), and there is software for building them, *cedar* (Lomp et al., 2016). Sandamirskaya (2014) shows how the same architectures could run on neuromorphic hardware.

> My own personal reservation with DFT is that it is not emergent. It doesn't arise naturally from populations of neurons. Or rather, it only *kind of* does - the activations of populations of neurons can be modeled by the field equation - it is a valid equation in that sense. It's just that the activation is entirely made up: x is something you *decide* exists in the brain. In some cases, there is evidence to suppose that it literally does exist: motor cortex neurons are tuned to reach direction (Georgopoulos et al., 1986), and Bastian and colleagues estimated a field over reach direction from their recordings and found it behaving as DFT predicts, preshaped by prior information about the upcoming reach (Bastian et al., 1998, 2003). Even this case is disputed, though: Churchland et al. (2012) argue that motor cortex is better described as a dynamical system in which reach direction is not explicitly represented at all. But there doesn't have to be such evidence. You are free to choose any parameter (or set of parameters) and then model behavior as if a population of neurons exists somewhere in the brain that is activating or inhibiting along the dimensions of that feature space, even if there is no evidence to suppose that such a population of neurons exists at all. It is nicer if we could somehow determine what feature spaces exist in the central nervous system, and then build up DFT from that. In some cases, such as parts of the visual cortex, this is somewhat tractable, but I think in general, it is analogous to the "black box" problem of artificial neural networks, where understanding the internal representation of the network is as yet, an unsolved problem (at least, to anyone's satisfaction - we literally do know the internal representations, since they exist in their entirety on hard drives; the problem is just that a human mind has trouble understanding them). See Chaudhuri et al. (2019) for a very cool paper on doing exactly this in the mammalian head direction circuit: from the neurons' activity alone, without being told what they encode, they found that it lies on a ring, and decoded head direction from it. The fruit fly's head direction circuit is an even more literal case: its neurons are physically arranged in a ring, and their activity behaves like a ring attractor, about as close to a dynamic neural field as real tissue gets (Seelig & Jayaraman, 2015; Kim et al., 2017).

### 3.4 How DST concepts map onto DFT

| DST concept | Its form in DFT |
|---|---|
| State | The activation pattern over all the fields. Summing all the terms of the field equation gives the activation value over the feature space of interest. That spread of value is the state the system is currently in. E.g., if there is no peak above threshold, the system is in its resting state. |
| Attractor | A self-stabilized peak, or the flat sub-threshold resting state |
| Stability | How strongly the field's interactions restore a peak after a disturbance. A peak is more stable with stronger local excitation, stronger inhibition (against rival peaks), a resting level $h$ closer to threshold, stronger input, and less noise. |
| Collective variable | The location and strength of a peak, which is one number standing for a whole population of neurons |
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

![Two simulated fields over reach direction on a B trial: with weak interaction the peak at B fades and the reach goes to A; with strong interaction the peak at B persists and the reach goes to B](../assets/research/primer/a-not-b.svg)

*A simulated B trial, after several reaches to A (made-up parameters, following the logic of Thelen et al., 2001, not their model). Red is above threshold. The two runs are identical except for the strength of local excitation in the kernel. At "reach", a boost of the resting level turns whatever the field holds into a reach.*

Interestingly, this nails DST down enough to make predictions that the traditional Piaget concept account does not: longer delays should make the error more likely (because the specific input will decay towards zero); more distinctive covers should reduce the error (because the task input becomes differentiated instead of uniform for A and B); and changing the infant's posture between the A and B trials should reduce the error (because the memory trace was built in a different body configuration, and therefore will be close to zero in the new body posture). Smith et al. (1999) found that standing the infant up for the B trials did reduce the error. Schöner and Thelen (2006) used the same approach to explain infant **habituation**, the drop in looking at something seen repeatedly, which underlies many of the [findings](../requirements/research/README.md) of interest to the Artie Project.

---

## Part 4: Reinforcement from Sensorimotor Predictability

### 4.1 The claim

RSP is the newest of the three theories, proposed for infants by Ravid-Roth et al. (2025). It says that infants repeat actions not because the actions achieve a goal, but because the actions produce consistent, expected sensory feedback. **Predictability is itself the reward.** No food, praise, or other external reward is needed: an action whose consequences the infant can predict is reinforced, and becomes more likely.

It extends to infants a line of work on adults, under the name "motivation from control". In those experiments, people press keys more readily when each press has an immediate, perceptible effect, even a meaningless one, such as a flash on the screen (Eitam, Kennedy & Higgins, 2013).

### 4.2 The infant evidence

Several classic infant findings fit RSP, though most were not designed to test it:

- **The mobile paradigm.** A ribbon ties one of the infant's ankles to a mobile hanging above the crib, so that kicking moves the mobile. Infants soon kick that leg much more (Rovee & Rovee, 1969). Spisak et al. (2026) reproduced this and two more recent variants in a computational model, and found, by removing parts of the model one at a time, that it needed action-outcome prediction, exploration, and motor noise to match the infants.
- **Sucking for the mother's voice.** Newborns learn to change their pattern of sucking when that pattern plays their mother's voice ([F-A3](../requirements/research/auditory.md#f-a3-mothers-voice); DeCasper & Fifer, 1980).
- **Keeping the hand in a beam of light** ([F-M5](../requirements/research/motor.md#f-m5-arm-into-a-beam-of-light)) and **seeing and feeling the same touch** ([F-V2](../requirements/research/visual.md#f-v2-body-perception)): both are cases of acting to keep sensory consequences predictable.

Ravid-Roth et al. (2025) also report preliminary results from a gaze-contingent eye-tracking study and a longitudinal machine-learning project, but as [theories.md](./theories.md#comparing-dst-ngst-and-rsp) notes, the evidence base is small.

### 4.3 What a mechanism needs

An RSP mechanism has three parts:

1. A **forward model**: something that predicts the sensory consequences of a motor command, such as the pressure and milk flow that a suck will produce.
2. A **comparison** of the predicted consequences with what is actually sensed. The better they match, the larger the reward.
3. A **reinforcement learning** rule, which makes rewarded actions more likely.

RSP leaves two questions open. First, it does not say where the first actions come from: something has to produce movements before any of them can be reinforced, and in Spisak et al.'s model, that is exploration and motor noise. Second, a learner rewarded only for predictability could settle for the most predictable action available, such as lying still, which infants don't do. This is a version of the "dark room problem" raised against prediction-based theories of the brain. Curiosity-based models of intrinsic motivation avoid it by rewarding *learning progress*: how fast predictions are improving, rather than how good or how bad they are. In Oudeyer, Kaplan & Hafner's (2007) model, this keeps a robot away both from situations that are too predictable, where there is nothing left to learn, and from those that are too unpredictable, where nothing can be learned.

---

## Part 5: Putting the pieces together

> This Part is a proposed synthesis of the above information. It is interesting to think about, but isn't really part of the background information this primer sets out to provide. Feel free to skip it if you've now gotten everything you needed from this document. Additionally, this section is the least hand-edited and is the least vetted by a human, at least from 5.2 on.

### 5.1 A shared history

While NGST and DST are typically presented as alternatives, this need not be the case. In fact, Thelen and Smith actually recommended Edelman's original version of NGST as their preferred real-world mechanism for DST in the 90s:

> [We] suggest a *neurologically plausible* mechanism of the ontogeny of cognition and action that is entirely harmonious with general dynamic principles. To do this we invoke the selectionist theory of Gerald M. Edelman (1987, 1988, 1992), an inclusive and elegant account that encompasses embryology, neuroembryology, and behavior. Edelman's *theory of neuronal group selection* fits our basic requirement for a plausible account of ontogeny: that there be no homunculus in the brain or in the genes directing the process.

(Thelen & Smith, 1994, pp. xx-xxi, emphasis is their own)

DFT came from a different line of work. Schöner's group developed dynamic fields in the 1990s, building on Amari's mathematics, to model how movements are prepared (Schöner, Kopecz & Erlhagen, 1997; Erlhagen & Schöner, 2002). The A-not-B model (Thelen et al., 2001), with Thelen and Smith among its authors, brought DFT into infant development. Since then, DFT has become the main way of modeling developmental DST at the level of neural populations, particularly in the work of Spencer, Schöner and colleagues (Spencer et al., 2011; Schöner & Spencer, 2016), while coupled oscillator models like HKB remain the usual tool for rhythmic coordination. NGST, meanwhile, was taken up mainly in developmental neurology and pediatric physical therapy, through Hadders-Algra's work on general movements.

### 5.2 Different timescales of one system

Parts 2 and 3 of this work describe different timescales of the same system, which makes them easier to combine than they first appear:

| | NGST | DFT |
|---|---|---|
| Timescale | Slow: weeks to months | Fast: tens of milliseconds to seconds, plus the slower memory trace |
| What changes | Which connections exist, and how strong they are | Activation, given the connections |
| Variability | The raw material for behavior selection | Noise |
| Main concern | Where the repertoire comes from, and how it is narrowed | How a repertoire produces stable, flexible behavior |

One way to put them together: **selection shapes the kernel, the inputs, and the memory traces; dynamics run on what selection has shaped**. An early field with broad, weak interactions and a lot of noise would produce varied, unstable activity that is not tuned to the situation: Hadders-Algra's primary variability. Value-gated changes to the memory traces and to the coupling between fields, accumulated over many episodes, would then make some peaks easier to form in some contexts than in others: secondary variability. In this picture, NGST's "transition" and DFT's "developmental change in a parameter" are two descriptions of the same thing.

### 5.3 The synthesis as a control loop

The piece missing from that picture is the value signal: what decides which changes to keep. DFT's memory trace, as written in 3.3, strengthens wherever the field has been active, whatever the result. NGST requires a value signal, but doesn't say what it is. RSP can supply one. Put together, the three theories make a control system, represented here as a control theory diagram:

![The synthesis drawn as a signal chain: noise and drive enter a summing junction feeding a motor field, which commands the plant; sensors feed a sensory field; a prediction field, driven by an efference copy of the command, is subtracted from it to give a prediction error; the error becomes a value signal, which multiplies an eligibility trace of the motor field's activity to update memory traces, and these feed back into the motor field](../assets/research/primer/synthesis-chain.svg)

*The synthesis as a signal chain. Block colors show which theory each part comes from. Solid lines carry signals; dashed lines change a block's parameters rather than its input.*

In control terms, the parts are these:

- The **plant** is what is being controlled: the body and the part of the world it acts on. The fields never see it directly, only through the **sensors**.
- The **controller** is a motor field. Its input is the sum, at the first summing junction, of a **drive** (a boost to the resting level $h$, which decides whether to act at all), **noise**, and **preshaping** from the memory traces. Its output, a peak, is the **command** sent to the plant. The noise works like *dither* in an engineering control system: a small random signal added on purpose, so that the system keeps trying slightly different commands. It is NGST's primary variability.
- The **sensory field** holds what the sensors report, as activation over the same kind of feature dimension.
- The **prediction field** is a **forward model**: from an *efference copy* of the command (a copy of the outgoing signal, branched off before it reaches the plant), it predicts what the sensors should report.
- The **comparator**, the second summing junction (Σ), subtracts the prediction from what was sensed. Its output is the **prediction error** $e(t)$. The error does two jobs. It trains the forward model, so that its predictions improve. And it is turned into **value**, $v(t)$, which is high when the error is small: one simple choice is $v(t) = \exp\big(-e(t)^2/\epsilon^2\big)$, where $\epsilon$ sets how close counts as close.

That much is the **fast loop**: one movement, its consequences, and how well they were predicted, over milliseconds to seconds. The **slow loop** underneath is where development happens. It multiplies the value by an **eligibility trace**, a short-lived record of where the motor field was active, and adds the product to the **memory traces**. The memory traces feed back into the controller as preshaping, so commands that were followed by well-predicted consequences become easier to produce. Above both loops, **maturation** changes the fields' own parameters with age, as in the spatial precision hypothesis of 3.4, whatever the experience.

Two things make this loop different from a textbook feedback controller. First, there is no **reference input**: nothing outside the system says what the output should be. The comparator compares sensation with the system's own prediction, so the "target" is generated internally, and it moves as the forward model learns. Second, the controller is not tuned by following the error downhill, as gradient descent would. The error is reduced to a single number, the value, which says only *how well* the last attempt went, not *which way* to change it. Which way comes from the dither: the noise proposes, the value selects. That is selection in NGST's sense, rather than error correction.

In equations, the change from 3.3 is small. The memory trace's build-up term is multiplied by the value signal:

$$
\tau_l \dot{u}_l(x,t) = v(t)\,\lambda_{\text{build}}\big(-u_l + \sigma(u)\big)\,\sigma(u) \;-\; \lambda_{\text{decay}}\,u_l\,\big(1 - \sigma(u)\big)
$$

This is the three-factor rule of 2.1 written in DFT's terms: the field's own activity, $\sigma(u)$, marks *where* to change, and the value signal says *whether* to. Because the value arrives after the action, the activity has to be held for a moment until it does, which is the eligibility trace's job (Gerstner et al., 2018). In the figure, it stands between the motor field and the multiplier (×). DFT architectures already contain something close to the comparator: a **condition of satisfaction** field, which detects when the perceived outcome of an action matches the intended one, and switches the behavior off (Sandamirskaya & Schöner, 2010). Here, the same match is also a learning signal.

Each theory then contributes what it is best at:

| | Contributes | Without it |
|---|---|---|
| **NGST** | The dither (spontaneous activity, a prepatterned but broad repertoire), and the slow loop, in which change is selection | Nothing to select from; no account of the transition from primary to secondary variability |
| **DFT** | The fields: how the controller, sensors and forward model behave moment to moment, with stable patterns, decisions and working memory | Selection has nothing concrete to act on, and no account of the timing and stability of behavior |
| **RSP** | The forward model and comparator, and so what the value signal is | Selection by an unspecified value, or a memory trace that strengthens everything |

### 5.4 Worked example: sucking, swallowing and breathing

[P1](./projects/P1-oral-cavity.md) builds an infant oral cavity with a soft tongue, and asks how an infant learns to breathe, suck, and swallow together ([F-M2](../requirements/research/motor.md#f-m2-breathing-sucking-and-swallowing)). Here is the same chain set up for that task:

![The same signal chain with feeding-specific labels: hunger as the drive; suck and swallow fields as the controller; brainstem rhythm generators, the mouth and milk as the plant; pressure, milk in the throat and airflow as the sensors; prediction fields for the expected pressure, bolus and airflow](../assets/research/primer/feeding-chain.svg)

*The chain of 5.3, set up for feeding.*

**The plant includes the rhythm generators.** Sucking, swallowing and breathing are each driven by a **central pattern generator** in the brainstem: a circuit that produces a rhythm without needing a rhythmic input (Marder & Bucher, 2001; Barlow, 2009). The fields therefore don't need to command every movement of the tongue. They set the parameters of rhythms that already exist: how hard to suck, and where in the breathing cycle to swallow. That fits the findings. Swallow rhythm is already stable at the first bottle feeds, around 30 weeks after fertilization, and suck rhythm gets faster and steadier with age whether or not the infant has been feeding ([F-M16](../requirements/research/motor.md#f-m16-preterm-suck-rhythm-matures-with-age)). What has to be learned is how the rhythms fit together. In control terms, this is **hierarchical control**: a slow outer controller (the fields) adjusting the setpoints of fast inner ones (the rhythm generators). For P1, the rhythm generators could be simple oscillators, and the fields would only have to coordinate them.

**The fields.** Two are enough to show the idea:

- A **suck-strength field** over intraoral vacuum. Its feature dimension runs from no vacuum to about −150 mmHg, roughly the strongest seen in breastfeeding ([F-M23](../requirements/research/motor.md#f-m23-vacuum-and-tongue-movement-in-breastfeeding)). A peak at a value is a command to suck that hard.
- A **swallow-timing field** over the phase of the breathing cycle. Its feature dimension wraps around, like a direction, and a peak at a phase is a command to swallow there.

**The sensors and the forward model.** The sensors are the ones P1 measures anyway ([P1-BP1](./projects/P1-oral-cavity.md#p1-bp1-plausibility-protocol-for-f-m2)): pressure in the mouth, pressure in the pharynx (milk arriving in the throat), and airflow through the nose. The forward model predicts each from the command: this much vacuum should bring this much milk; a swallow at this phase should interrupt the airflow for this long. A swallow closes the airway for about half a second ([F-M19](../requirements/research/motor.md#f-m19-breathing-is-reduced-during-bottle-feeding)), so every swallow has a predictable cost in breathing, and how predictable it is depends on where in the breath it falls.

**The drive and the end of a feed.** The drive is a boost to the fields' resting level, which turns a sub-threshold preference into a peak, as in boost-driven detection (3.3). It has two sources, added together: hunger, and a nipple (or anything like one) sensed in the mouth. Hunger alone isn't enough: a newborn doesn't start trying to feed with nothing in its mouth. Something in the mouth alone is enough for a moment: a newborn will suck on a finger even when it isn't hungry ([F-M24](../requirements/research/motor.md#f-m24-non-nutritive-sucking-at-birth)). With both, the boost is strong enough to hold the peaks up for a whole feed. Satiety ends the feed, which is a condition of satisfaction in the sense of 5.3.

**How the loop would reproduce the findings.** The swallow-timing field shows it best:

![Four stacked panels: the breathing cycle, with inspiration and expiration marked; then the swallow-timing field early, with practice, and mature. Early, the field is noisy and below threshold almost everywhere, and swallows fall throughout the cycle. With practice, a broad bump forms near the end of inspiration and swallows cluster around it. Mature, a sharp peak sits at the end of inspiration and swallows fall there](../assets/research/primer/swallow-field.svg)

*The swallow-timing field over development (schematic, made-up values). Ticks show where individual swallows fall.*

1. **Early.** At the first feeds, the field is broad, weak and noisy, so where a swallow falls is decided mainly by noise. That is primary variability, and it is what's seen: at 14-48 hours, term newborns swallow in every phase of breathing, with no pattern accounting for more than about a quarter of swallows. Preterm infants at 33 weeks after fertilization or younger often make runs of swallows with no breath between them (16.6% of swallows). (Bamford et al., 1992, and Gewolb & Vice, 2006, both in [F-M2](../requirements/research/motor.md#f-m2-breathing-sucking-and-swallowing).)
2. **With practice.** Swallows at different phases have different consequences. A swallow in the middle of a breath cuts the airflow off and leaves the next breath irregular. A swallow at the end of inspiration, when the airflow is about to reverse anyway, disturbs it least. *If* the forward model can predict the airflow after the second kind better than after the first, then the value is higher there, and the slow loop builds the memory trace at the end of inspiration. This is the hypothesis that the worked example rests on, and P1 could test it directly.
3. **Mature.** The memory trace, together with maturation strengthening the kernel, produces a stable peak at the end of inspiration: secondary variability. That is also what's seen. At 30-31 weeks after fertilization, preterm infants swallow mostly in pauses in breathing; after about 33 weeks, mostly at the end of inspiration ([F-M17](../requirements/research/motor.md#f-m17-swallowing-moves-to-the-end-of-inspiration)), while breathing during runs of swallows becomes steadier and swallows with no breath between them fall to 1.5% of swallows by term ([F-M2](../requirements/research/motor.md#f-m2-breathing-sucking-and-swallowing)).

The suck-strength field would develop in the same way, as the forward model learns how much milk a given vacuum brings: infants suck harder as they mature ([F-M17](../requirements/research/motor.md#f-m17-swallowing-moves-to-the-end-of-inspiration)), and take more milk per suck ([F-M15](../requirements/research/motor.md#f-m15-suck-and-swallow-rhythm-in-the-first-month)). And when milk flows, its arrival in the throat is strong input to the swallow field, which would explain why infants make fewer sucks per swallow during nutritive sucking ([F-M22](../requirements/research/motor.md#f-m22-nutritive-and-non-nutritive-sucking)).

**Maturation or learning?** Several of these findings follow age rather than feeding experience: suck rhythm matures with age, not with time since birth ([F-M16](../requirements/research/motor.md#f-m16-preterm-suck-rhythm-matures-with-age)), and Bu'Lock et al. (1990) reached the same conclusion for coordination ([F-M17](../requirements/research/motor.md#f-m17-swallowing-moves-to-the-end-of-inspiration)). On the other hand, where term infants' swallows fall in the breath shifts after their first week of feeding ([F-M20](../requirements/research/motor.md#f-m20-swallowing-and-breathing-over-the-first-year)). The chain has a separate path for each: maturation changes the fields' parameters on a fixed schedule, and the slow loop changes the memory traces with experience. That makes the question testable in P1: hold the age schedule fixed and vary the number of feeds, or the reverse, and see which path the robot needs to match the infant data.

**The plant matters.** Infants coordinate differently on different bottles ([F-M21](../requirements/research/motor.md#f-m21-breastfeeding-compared-with-bottle-feeding)). With the controller unchanged, a different plant gives different behavior, so P1 has to choose its nipple and bottle and report them.

**Taking the chain apart.** The architecture also suggests a way to compare the theories, by removing parts, as Spisak et al. did, and asking which version matches the infant data:

| Version | What's removed | Closest to | What it would predict for feeding |
|---|---|---|---|
| Full | Nothing | The synthesis | Swallows move to the end of inspiration, with practice and with age |
| No value gating | The multiplier: memory traces build wherever there is activity | Pure DFT | The trace reinforces whatever is most common early (mid-expiration, in the first days; F-M20), so the early pattern is locked in rather than replaced |
| No field dynamics | The fields: selection over a fixed set of suck-swallow patterns | Pure NGST | Change comes in jumps between patterns, not as a peak narrowing and drifting |
| No prediction | The forward model: value comes from milk alone | Reward for intake | Suck as hard and swallow as often as possible, whatever the cost to breathing, up to the point where ventilation stops (about 1.4 swallows a second; F-M19) |
| No maturation | The age schedule | Learning only | Coordination follows the number of feeds, not age, which F-M16 and F-M17 contradict |

---

## References

Each entry is shown with its key in [references.bib](./references.bib). DOIs were checked against Crossref or OpenAlex on 2026-12-16, 2026-12-18 and 2026-12-21.

**Part 1: Developmental biology**

- Ahmad, S., Huynh, K. M., Lin, G., & Yap, P.-T. (2026). The shifting landscape of brain-wide myelination across the human lifespan. *Nature Communications*. DOI [10.1038/s41467-026-77073-3](https://doi.org/10.1038/s41467-026-77073-3) (`ahmad-shifting`)
- Ayala, R., Shu, T., & Tsai, L.-H. (2007). Trekking across the brain: The journey of neuronal migration. *Cell*. DOI [10.1016/j.cell.2006.12.021](https://doi.org/10.1016/j.cell.2006.12.021) (`ayala-trekking`)
- Blankenship, A. G., & Feller, M. B. (2009). Mechanisms underlying spontaneous patterned activity in developing neural circuits. *Nature Reviews Neuroscience*. DOI [10.1038/nrn2759](https://doi.org/10.1038/nrn2759) (`blankenship-mechanisms`)
- Changeux, J.-P., & Danchin, A. (1976). Selective stabilisation of developing synapses as a mechanism for the specification of neuronal networks. *Nature*. DOI [10.1038/264705a0](https://doi.org/10.1038/264705a0) (`changeux-selective`)
- Dekkers, M. P. J., Nikoletopoulou, V., & Barde, Y.-A. (2013). Death of developing neurons: New insights and implications for connectivity. *Journal of Cell Biology*. DOI [10.1083/jcb.201306136](https://doi.org/10.1083/jcb.201306136) (`dekkers-death`)
- Deoni, S. C. L., Dean, D. C., Remer, J., Dirks, H., & O'Muircheartaigh, J. (2015). Cortical maturation and myelination in healthy toddlers and young children. *NeuroImage*. DOI [10.1016/j.neuroimage.2015.04.058](https://doi.org/10.1016/j.neuroimage.2015.04.058) (`deoni-cortical`)
- de Vries, J. I. P., Visser, G. H. A., & Prechtl, H. F. R. (1982). The emergence of fetal behaviour. I. Qualitative aspects. *Early Human Development*. DOI [10.1016/0378-3782(82)90033-0](https://doi.org/10.1016/0378-3782(82)90033-0) (`devries-emergence`)
- Gewolb, I. H., & Vice, F. L. (2006). Maturational changes in the rhythms, patterning, and coordination of respiration and swallow during feeding in preterm and term infants. *Developmental Medicine & Child Neurology*. DOI [10.1017/S001216220600123X](https://doi.org/10.1017/S001216220600123X) (`gewolb-maturational`)
- Gierer, A., & Meinhardt, H. (1972). A theory of biological pattern formation. *Kybernetik*. DOI [10.1007/BF00289234](https://doi.org/10.1007/BF00289234) (`gierer-theory`)
- Greene, N. D. E., & Copp, A. J. (2014). Neural tube defects. *Annual Review of Neuroscience*. DOI [10.1146/annurev-neuro-062012-170354](https://doi.org/10.1146/annurev-neuro-062012-170354) (`greene-neural`)
- Hensch, T. K. (2005). Critical period plasticity in local cortical circuits. *Nature Reviews Neuroscience*. DOI [10.1038/nrn1787](https://doi.org/10.1038/nrn1787) (`hensch-critical`)
- Hepper, P. G., & Shahidullah, B. S. (1994). Development of fetal hearing. *Archives of Disease in Childhood: Fetal and Neonatal Edition*. DOI [10.1136/fn.71.2.F81](https://doi.org/10.1136/fn.71.2.F81) *(from the abstract)* (`hepper-development`)
- Huang, S., Eichler, G., Bar-Yam, Y., & Ingber, D. E. (2005). Cell fates as high-dimensional attractor states of a complex gene regulatory network. *Physical Review Letters*. DOI [10.1103/PhysRevLett.94.128701](https://doi.org/10.1103/PhysRevLett.94.128701) (`huang-cell`)
- Huttenlocher, P. R., & Dabholkar, A. S. (1997). Regional differences in synaptogenesis in human cerebral cortex. *Journal of Comparative Neurology*. DOI [10.1002/(SICI)1096-9861(19971020)387:2<167::AID-CNE1>3.0.CO;2-Z](https://doi.org/10.1002/(SICI)1096-9861(19971020)387:2%3C167::AID-CNE1%3E3.0.CO;2-Z) *(from the abstract)* (`huttenlocher-regional`)
- Katz, L. C., & Shatz, C. J. (1996). Synaptic activity and the construction of cortical circuits. *Science*. DOI [10.1126/science.274.5290.1133](https://doi.org/10.1126/science.274.5290.1133) (`katz-synaptic`)
- Kauffman, S. A. (1969). Metabolic stability and epigenesis in randomly constructed genetic nets. *Journal of Theoretical Biology*. DOI [10.1016/0022-5193(69)90015-0](https://doi.org/10.1016/0022-5193(69)90015-0) (`kauffman-metabolic`)
- Kostović, I., & Judaš, M. (2010). The development of the subplate and thalamocortical connections in the human foetal brain. *Acta Paediatrica*. DOI [10.1111/j.1651-2227.2010.01811.x](https://doi.org/10.1111/j.1651-2227.2010.01811.x) (`kostovic-development`)
- Levi-Montalcini, R. (1987). The nerve growth factor 35 years later. *Science*. DOI [10.1126/science.3306916](https://doi.org/10.1126/science.3306916) (`levimontalcini-nerve`)
- Lewis, T. L., Courchet, J., & Polleux, F. (2013). Cellular and molecular mechanisms underlying axon formation, growth, and branching. *Journal of Cell Biology*. DOI [10.1083/jcb.201305098](https://doi.org/10.1083/jcb.201305098) (`lewis-cellular`)
- Lichtman, J. W., & Colman, H. (2000). Synapse elimination and indelible memory. *Neuron*. DOI [10.1016/S0896-6273(00)80893-4](https://doi.org/10.1016/S0896-6273(00)80893-4) (`lichtman-synapse`)
- Lüchinger, A. B., Hadders-Algra, M., van Kan, C. M., & de Vries, J. I. P. (2008). Fetal onset of general movements. *Pediatric Research*. DOI [10.1203/PDR.0b013e31815ed03e](https://doi.org/10.1203/PDR.0b013e31815ed03e) (`luchinger-general`)
- Malik, S., et al. (2013). Neurogenesis continues in the third trimester of pregnancy and is suppressed by premature birth. *The Journal of Neuroscience*. DOI [10.1523/JNEUROSCI.4445-12.2013](https://doi.org/10.1523/JNEUROSCI.4445-12.2013) (`malik-neurogenesis`)
- Muñoz-Sanjuán, I., & Brivanlou, A. H. (2002). Neural induction, the default model and embryonic stem cells. *Nature Reviews Neuroscience*. DOI [10.1038/nrn786](https://doi.org/10.1038/nrn786) (`munozsanjuan-neural`)
- Nowakowski, T. J., et al. (2017). Spatiotemporal gene expression trajectories reveal developmental hierarchies of the human cortex. *Science*. DOI [10.1126/science.aap8809](https://doi.org/10.1126/science.aap8809) (`nowakowski-spatiotemporal`)
- O'Leary, D. D. M., Chou, S.-J., & Sahara, S. (2007). Area patterning of the mammalian cortex. *Neuron*. DOI [10.1016/j.neuron.2007.10.010](https://doi.org/10.1016/j.neuron.2007.10.010) (`oleary-area`)
- Oppenheim, R. W. (1991). Cell death during development of the nervous system. *Annual Review of Neuroscience*. DOI [10.1146/annurev.ne.14.030191.002321](https://doi.org/10.1146/annurev.ne.14.030191.002321) (`oppenheim-cell`)
- Rakic, P. (1988). Specification of cerebral cortical areas. *Science*. DOI [10.1126/science.3291116](https://doi.org/10.1126/science.3291116) (`rakic-specification`)
- Silbereis, J. C., Pochareddy, S., Zhu, Y., Li, M., & Sestan, N. (2016). The cellular and molecular landscapes of the developing human central nervous system. *Neuron*. DOI [10.1016/j.neuron.2015.12.008](https://doi.org/10.1016/j.neuron.2015.12.008) (`silbereis-cellular`)
- Sperry, R. W. (1963). Chemoaffinity in the orderly growth of nerve fiber patterns and connections. *PNAS*. DOI [10.1073/pnas.50.4.703](https://doi.org/10.1073/pnas.50.4.703) (`sperry-chemoaffinity`)
- Stern, C. D. (2005). Neural induction: old problem, new findings, yet more questions. *Development*. DOI [10.1242/dev.01794](https://doi.org/10.1242/dev.01794) *(from the abstract)* (`stern-neural`)
- Stiles, J., & Jernigan, T. L. (2010). The basics of brain development. *Neuropsychology Review*. DOI [10.1007/s11065-010-9148-4](https://doi.org/10.1007/s11065-010-9148-4) (`stiles-basics`)
- Turing, A. M. (1952). The chemical basis of morphogenesis. *Philosophical Transactions of the Royal Society B*. DOI [10.1098/rstb.1952.0012](https://doi.org/10.1098/rstb.1952.0012) (`turing-chemical`)
- Wiesel, T. N., & Hubel, D. H. (1963). Single-cell responses in striate cortex of kittens deprived of vision in one eye. *Journal of Neurophysiology*. DOI [10.1152/jn.1963.26.6.1003](https://doi.org/10.1152/jn.1963.26.6.1003) (`wiesel-singlecell`)
- Wolpert, L. (1969). Positional information and the spatial pattern of cellular differentiation. *Journal of Theoretical Biology*. DOI [10.1016/S0022-5193(69)80016-0](https://doi.org/10.1016/S0022-5193(69)80016-0) (`wolpert-positional`)
- For a textbook treatment of all of Part 1: Gilbert and Barresi, *Developmental Biology*, or Wolpert et al., *Principles of Development* (any recent edition). *(Pick one and check sections against it.)*

**Part 2: Neuronal group selection**

- Blumberg, M. S., Marques, H. G., & Iida, F. (2013). Twitching in sensorimotor development from sleeping rats to robots. *Current Biology*. DOI [10.1016/j.cub.2013.04.075](https://doi.org/10.1016/j.cub.2013.04.075) (`blumberg-twitching`)
- Edelman, G. M. (1987). *Neural Darwinism: The Theory of Neuronal Group Selection*. Basic Books. (`edelman-neuraldarwinism`)
- Edelman, G. M. (1993). Neural Darwinism: Selection and reentrant signaling in higher brain function. *Neuron*. DOI [10.1016/0896-6273(93)90304-a](https://doi.org/10.1016/0896-6273(93)90304-a) (`edelman-darwinism`)
- Einspieler, C., & Prechtl, H. F. R. (2005). Prechtl's assessment of general movements: A diagnostic tool for the functional assessment of the young nervous system. *Mental Retardation and Developmental Disabilities Research Reviews*. DOI [10.1002/mrdd.20051](https://doi.org/10.1002/mrdd.20051) *(from the abstract)* (`einspieler-assessment`)
- Friston, K. J., Tononi, G., Reeke, G. N., Sporns, O., & Edelman, G. M. (1994). Value-dependent selection in the brain: Simulation in a synthetic neural model. *Neuroscience*. DOI [10.1016/0306-4522(94)90592-4](https://doi.org/10.1016/0306-4522(94)90592-4) (`friston-valuedependent`)
- Gerstner, W., Lehmann, M., Liakoni, V., Corneil, D., & Brea, J. (2018). Eligibility traces and plasticity on behavioral time scales: Experimental support of neoHebbian three-factor learning rules. *Frontiers in Neural Circuits*. DOI [10.3389/fncir.2018.00053](https://doi.org/10.3389/fncir.2018.00053) (`gerstner-eligibility`)
- Hadders-Algra, M. (2000). The Neuronal Group Selection Theory: a framework to explain variation in normal motor development. *Developmental Medicine & Child Neurology*. DOI [10.1111/j.1469-8749.2000.tb00714.x](https://doi.org/10.1111/j.1469-8749.2000.tb00714.x) (`haddersalgra-ngst`)
- Hadders-Algra, M. (2010). Variation and variability: Key words in human motor development. *Physical Therapy*. DOI [10.2522/ptj.20100006](https://doi.org/10.2522/ptj.20100006) (`haddersalgra-variation`)
- Hadders-Algra, M. (2018). Early human motor development: From variation to the ability to vary and adapt. *Neuroscience & Biobehavioral Reviews*. DOI [10.1016/j.neubiorev.2018.05.009](https://doi.org/10.1016/j.neubiorev.2018.05.009) (`haddersalgra-early`) *(from the abstract)* (`haddersalgra-early`)
- Petersson, P., Waldenström, A., Fåhraeus, C., & Schouenborg, J. (2003). Spontaneous muscle twitches during sleep guide spinal self-organization. *Nature*. DOI [10.1038/nature01719](https://doi.org/10.1038/nature01719) (`petersson-spontaneous`)
- Prechtl, H. F. R., et al. (1997). An early marker for neurological deficits after perinatal brain lesions. *The Lancet*. DOI [10.1016/S0140-6736(96)10182-3](https://doi.org/10.1016/S0140-6736(96)10182-3) (`prechtl-early`)
- Schultz, W., Dayan, P., & Montague, P. R. (1997). A neural substrate of prediction and reward. *Science*. DOI [10.1126/science.275.5306.1593](https://doi.org/10.1126/science.275.5306.1593) (`schultz-neural`)
- Sporns, O., & Edelman, G. M. (1993). Solving Bernstein's problem: A proposal for the development of coordinated movement by selection. *Child Development*. DOI [10.2307/1131321](https://doi.org/10.2307/1131321) (`sporns-solving`)
- Tononi, G., Sporns, O., & Edelman, G. M. (1992). Reentry and the problem of integrating multiple cortical areas: Simulation of dynamic integration in the visual system. *Cerebral Cortex*. DOI [10.1093/cercor/2.4.310](https://doi.org/10.1093/cercor/2.4.310) (`tononi-reentry`)

**Part 3: Dynamic systems and dynamic fields**

- Amari, S. (1977). Dynamics of pattern formation in lateral-inhibition type neural fields. *Biological Cybernetics*. DOI [10.1007/BF00337259](https://doi.org/10.1007/BF00337259) (`amari-dynamics`)
- Bastian, A., Riehle, A., Erlhagen, W., & Schöner, G. (1998). Prior information preshapes the population representation of movement direction in motor cortex. *NeuroReport*. DOI [10.1097/00001756-199801260-00025](https://doi.org/10.1097/00001756-199801260-00025) (`bastian-prior`)
- Bastian, A., Schöner, G., & Riehle, A. (2003). Preshaping and continuous evolution of motor cortical representations during movement preparation. *European Journal of Neuroscience*. DOI [10.1046/j.1460-9568.2003.02906.x](https://doi.org/10.1046/j.1460-9568.2003.02906.x) (`bastian-preshaping`)
- Chaudhuri, R., Gerçek, B., Pandey, B., Peyrache, A., & Fiete, I. (2019). The intrinsic attractor manifold and population dynamics of a canonical cognitive circuit across waking and sleep. *Nature Neuroscience*. DOI [10.1038/s41593-019-0460-x](https://doi.org/10.1038/s41593-019-0460-x). Open-access preprint: DOI [10.1101/516021](https://doi.org/10.1101/516021) (`chaudhuri-intrinsic`)
- Churchland, M. M., et al. (2012). Neural population dynamics during reaching. *Nature*. DOI [10.1038/nature11129](https://doi.org/10.1038/nature11129) (`churchland-neural`)
- Collins, S., Ruina, A., Tedrake, R., & Wisse, M. (2005). Efficient bipedal robots based on passive-dynamic walkers. *Science*. DOI [10.1126/science.1107799](https://doi.org/10.1126/science.1107799) (`collins-efficient`)
- Georgopoulos, A. P., Schwartz, A. B., & Kettner, R. E. (1986). Neuronal population coding of movement direction. *Science*. DOI [10.1126/science.3749885](https://doi.org/10.1126/science.3749885) (`georgopoulos-neuronal`)
- Haken, H., Kelso, J. A. S., & Bunz, H. (1985). A theoretical model of phase transitions in human hand movements. *Biological Cybernetics*. DOI [10.1007/BF00336922](https://doi.org/10.1007/BF00336922) (`haken-theoretical`)
- Hoyt, D. F., & Taylor, C. R. (1981). Gait and the energetics of locomotion in horses. *Nature*. DOI [10.1038/292239a0](https://doi.org/10.1038/292239a0) (`hoyt-gait`)
- Jancke, D., et al. (1999). Parametric population representation of retinal location: Neuronal interaction dynamics in cat primary visual cortex. *Journal of Neuroscience*. DOI [10.1523/JNEUROSCI.19-20-09016.1999](https://doi.org/10.1523/JNEUROSCI.19-20-09016.1999) (`jancke-parametric`)
- Kelso, J. A. S., Scholz, J. P., & Schöner, G. (1986). Nonequilibrium phase transitions in coordinated biological motion: Critical fluctuations. *Physics Letters A*. DOI [10.1016/0375-9601(86)90359-2](https://doi.org/10.1016/0375-9601(86)90359-2) (`kelso-nonequilibrium`)
- Kim, S. S., Rouault, H., Druckmann, S., & Jayaraman, V. (2017). Ring attractor dynamics in the *Drosophila* central brain. *Science*. DOI [10.1126/science.aal4835](https://doi.org/10.1126/science.aal4835) (`kim-ring`)
- Lomp, O., et al. (2016). Developing Dynamic Field Theory architectures for embodied cognitive systems with cedar. *Frontiers in Neurorobotics*. DOI [10.3389/fnbot.2016.00014](https://doi.org/10.3389/fnbot.2016.00014) (`lomp-architectures`)
- McGeer, T. (1990). Passive dynamic walking. *The International Journal of Robotics Research*. DOI [10.1177/027836499000900206](https://doi.org/10.1177/027836499000900206) (`mcgeer-passive`)
- Sandamirskaya, Y. (2014). Dynamic neural fields as a step toward cognitive neuromorphic architectures. *Frontiers in Neuroscience*. DOI [10.3389/fnins.2013.00276](https://doi.org/10.3389/fnins.2013.00276) (`sandamirskaya-neuromorphic`)
- Scheffer, M., et al. (2009). Early-warning signals for critical transitions. *Nature*. DOI [10.1038/nature08227](https://doi.org/10.1038/nature08227) (`scheffer-earlywarning`)
- Scholz, J. P., Kelso, J. A. S., & Schöner, G. (1987). Nonequilibrium phase transitions in coordinated biological motion: Critical slowing down and switching time. *Physics Letters A*. DOI [10.1016/0375-9601(87)90038-7](https://doi.org/10.1016/0375-9601(87)90038-7) (`scholz-nonequilibrium`)
- Schöner, G., Dose, M., & Engels, C. (1995). Dynamics of behavior: Theory and applications for autonomous robot architectures. *Robotics and Autonomous Systems*. DOI [10.1016/0921-8890(95)00049-6](https://doi.org/10.1016/0921-8890(95)00049-6) (`schoner-behavior`)
- Schöner, G., & Kelso, J. A. S. (1988). Dynamic pattern generation in behavioral and neural systems. *Science*. DOI [10.1126/science.3281253](https://doi.org/10.1126/science.3281253) (`schoner-pattern`)
- Schöner, G., Spencer, J. P., & the DFT Research Group (2016). *Dynamic Thinking: A Primer on Dynamic Field Theory*. Oxford University Press. DOI [10.1093/acprof:oso/9780199300563.001.0001](https://doi.org/10.1093/acprof:oso/9780199300563.001.0001). **The** textbook for Part 3, with exercises and simulators. (`schoner-thinking`)
- Schöner, G., & Thelen, E. (2006). Using dynamic field theory to rethink infant habituation. *Psychological Review*. DOI [10.1037/0033-295X.113.2.273](https://doi.org/10.1037/0033-295X.113.2.273) (`dft-habituation`)
- Schutte, A. R., Spencer, J. P., & Schöner, G. (2003). Testing the dynamic field theory: Working memory for locations becomes more spatially precise over development. *Child Development*. DOI [10.1111/1467-8624.00614](https://doi.org/10.1111/1467-8624.00614) (`schutte-testing`)
- Seelig, J. D., & Jayaraman, V. (2015). Neural dynamics for landmark orientation and angular path integration. *Nature*. DOI [10.1038/nature14446](https://doi.org/10.1038/nature14446) (`seelig-neural`)
- Smith, L. B., & Thelen, E. (2003). Development as a dynamic system. *Trends in Cognitive Sciences*. DOI [10.1016/S1364-6613(03)00156-6](https://doi.org/10.1016/S1364-6613(03)00156-6) (`dst-tics-2003`)
- Smith, L. B., Thelen, E., Titzer, R., & McLin, D. (1999). Knowing in the context of acting: The task dynamics of the A-not-B error. *Psychological Review*. DOI [10.1037/0033-295X.106.2.235](https://doi.org/10.1037/0033-295X.106.2.235) (`smith-knowing`)
- Spencer, J. P., et al. (2011). Twenty years and going strong: A dynamic systems revolution in motor and cognitive development. *Child Development Perspectives*. DOI [10.1111/j.1750-8606.2011.00194.x](https://doi.org/10.1111/j.1750-8606.2011.00194.x) (`spencer-dynamic`)
- Thelen, E., & Fisher, D. M. (1982). Newborn stepping: An explanation for a "disappearing" reflex. *Developmental Psychology*. DOI [10.1037/0012-1649.18.5.760](https://doi.org/10.1037/0012-1649.18.5.760) (`thelen-newborn`)
- Thelen, E., Fisher, D. M., & Ridley-Johnson, R. (1984). The relationship between physical growth and a newborn reflex. *Infant Behavior and Development*. DOI [10.1016/S0163-6383(84)80007-7](https://doi.org/10.1016/S0163-6383(84)80007-7) (`thelen-relationship`)
- Thelen, E., Schöner, G., Scheier, C., & Smith, L. B. (2001). The dynamics of embodiment: A field theory of infant perseverative reaching. *Behavioral and Brain Sciences*. DOI [10.1017/S0140525X01003910](https://doi.org/10.1017/S0140525X01003910) (`thelen-embodiment`)
- Thelen, E., & Smith, L. B. (1994). *A Dynamic Systems Approach to the Development of Cognition and Action*. MIT Press. DOI [10.7551/mitpress/2524.001.0001](https://doi.org/10.7551/mitpress/2524.001.0001) (`thelen-systems`)
- Thelen, E., & Ulrich, B. D. (1991). Hidden skills: A dynamic systems analysis of treadmill stepping during the first year. *Monographs of the Society for Research in Child Development*. DOI [10.2307/1166099](https://doi.org/10.2307/1166099) (`thelen-hidden`)
- Wilson, H. R., & Cowan, J. D. (1973). A mathematical theory of the functional dynamics of cortical and thalamic nervous tissue. *Kybernetik*. DOI [10.1007/BF00288786](https://doi.org/10.1007/BF00288786) (`wilson-mathematical`)

**Part 4: Reinforcement from sensorimotor predictability**

- DeCasper, A. J., & Fifer, W. P. (1980). Of human bonding: Newborns prefer their mothers' voices. *Science*. DOI [10.1126/science.7375928](https://doi.org/10.1126/science.7375928) (`decasper-bonding`)
- Eitam, B., Kennedy, P. M., & Higgins, E. T. (2013). Motivation from control. *Experimental Brain Research*. DOI [10.1007/s00221-012-3370-7](https://doi.org/10.1007/s00221-012-3370-7) (`eitam-motivation`)
- Oudeyer, P.-Y., Kaplan, F., & Hafner, V. V. (2007). Intrinsic motivation systems for autonomous mental development. *IEEE Transactions on Evolutionary Computation*. DOI [10.1109/TEVC.2006.890271](https://doi.org/10.1109/TEVC.2006.890271) (`oudeyer-intrinsic`)
- Ravid-Roth, T., et al. (2025). Learning to move, moving to learn: A quarter century of insights into infant motor development. *Infant Behavior and Development*. DOI [10.1016/j.infbeh.2025.102131](https://doi.org/10.1016/j.infbeh.2025.102131) (`ravidroth-learning`) *(from the abstract)* (`ravidroth-learning`)
- Rovee, C. K., & Rovee, D. T. (1969). Conjugate reinforcement of infant exploratory behavior. *Journal of Experimental Child Psychology*. DOI [10.1016/0022-0965(69)90025-3](https://doi.org/10.1016/0022-0965(69)90025-3) (`rovee-conjugate`)
- Spisak, J., et al. (2026). A computational model of infant sensorimotor exploration in the mobile paradigm. *IEEE Transactions on Cognitive and Developmental Systems*. DOI [10.1109/tcds.2025.3635281](https://doi.org/10.1109/tcds.2025.3635281) (`spisak-mobile`) *(from the abstract)* (`spisak-mobile`)

**Part 5: Putting the pieces together**

- Bamford, O., Taciak, V., & Gewolb, I. H. (1992). The relationship between rhythmic swallowing and breathing during suckle feeding in term neonates. *Pediatric Research*. DOI [10.1203/00006450-199206000-00016](https://doi.org/10.1203/00006450-199206000-00016) (`bamford-swallowing`)
- Barlow, S. M. (2009). Central pattern generation involved in oral and respiratory control for feeding in the term infant. *Current Opinion in Otolaryngology & Head and Neck Surgery*. DOI [10.1097/MOO.0b013e32832b312a](https://doi.org/10.1097/MOO.0b013e32832b312a) (`barlow-cpg`)
- Bu'Lock, F., Woolridge, M. W., & Baum, J. D. (1990). Development of co-ordination of sucking, swallowing and breathing: Ultrasound study of term and preterm infants. *Developmental Medicine & Child Neurology*. DOI [10.1111/j.1469-8749.1990.tb08427.x](https://doi.org/10.1111/j.1469-8749.1990.tb08427.x) (`bulock-coordination`)
- Erlhagen, W., & Schöner, G. (2002). Dynamic field theory of movement preparation. *Psychological Review*. DOI [10.1037/0033-295X.109.3.545](https://doi.org/10.1037/0033-295X.109.3.545) (`erlhagen-dft`)
- Marder, E., & Bucher, D. (2001). Central pattern generators and the control of rhythmic movements. *Current Biology*. DOI [10.1016/S0960-9822(01)00581-4](https://doi.org/10.1016/S0960-9822(01)00581-4) (`marder-central`)
- Sandamirskaya, Y., & Schöner, G. (2010). An embodied account of serial order: How instabilities drive sequence generation. *Neural Networks*. DOI [10.1016/j.neunet.2010.07.012](https://doi.org/10.1016/j.neunet.2010.07.012) (`sandamirskaya-embodied`)
- Schöner, G., Kopecz, K., & Erlhagen, W. (1997). The dynamic neural field theory of motor programming: Arm and eye movements. *Advances in Psychology*. DOI [10.1016/S0166-4115(97)80011-8](https://doi.org/10.1016/S0166-4115(97)80011-8) (`schoner-motor`)

[Research plan](./README.md) | [Theories](./theories.md) | [Research glossary](./research-glossary.md)
