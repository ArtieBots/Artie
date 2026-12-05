# Research Protocol

[Back to Research Requirements](../requirements/research/README.md) | [Forward to Biological Plausibility](./biological-plausibility.md) | [Research plan](./README.md)

**Status: Draft.** This is the research methodology most Artie projects follow: how a project runs a
mechanism through the same experiments as human infants, and decides - and defends - whether the
mechanism reproduces what the infants do. How one mechanism is then compared with another is the
plausibility score, in [Biological Plausibility](./biological-plausibility.md). Comments welcome.

## Summary

A mechanism meets a set of [findings](../requirements/research/README.md), *with respect to a stated
set of experiments and at the levels those experiments measure*, when:

1. its implementation breaks no known biological constraint,
2. it is run through the same experiments as human infants,
3. on every primary outcome, it is shown to be *statistically equivalent* to the infants: the
   difference is shown to be smaller than a margin that is declared in advance, and
4. this holds on experiments it was not tuned on (held-out experiments).

Everything those tests depend on is written down and frozen before any data is collected: that is
[the protocol](#the-protocol). Its result is a claim with a fixed form. The last sentence of the
claim compares mechanisms, and comes from the [plausibility score](./biological-plausibility.md):

> Under protocol *X* (benchmark version *v*), mechanism *M* (implementing theory *T-…*) is
> admissible, and is statistically equivalent to *\<population\>* on *\<outcomes\>* of
> *\<findings F-…\>* within margins *Δ* (two one-sided tests, α = 0.05, *n* robot individuals,
> *n* human subjects), at the *\<levels\>* level. Compared with mechanism *M′*, it scores
> Δelpd = *a* (SE *b*) on held-out experiments.

For example, with invented numbers:

> Under protocol P1-BP1 (benchmark v1), the NGST sucking controller (implementing theory T-M3) is
> admissible, and is statistically equivalent to preterm infants on suck rate and sucks per
> swallow during bottle feeding (F-M2), within ±0.15 Hz and ±0.5 sucks per swallow (two one-sided
> tests, α = 0.05, 20 robot individuals, 24 infants), at the behavioral and physiological levels.
> Compared with the DST sucking controller (T-M2), it scores Δelpd = 6.2 (SE 2.1) on held-out
> experiments.

Since that's quite dense, let's break it down part by part:

| Part of the claim | What it means |
|---|---|
| Under protocol P1-BP1 (benchmark v1) | The fixed test plan for [P1](./projects/P1-oral-cavity.md#p1-bp1-plausibility-protocol-for-f-m2), written before any data was collected, run against version 1 of the list of experiments. A later version with more experiments could change the result. |
| the NGST sucking controller (implementing theory T-M3) | What is being judged: one specific controller, built on [Neuronal Group Selection Theory](./theories.md#t-m3-neuronal-group-selection-theory). |
| is admissible | Its design breaks none of the known hard biological constraints - for example, it gets no more feeding practice than an infant would. See [Claim 0](#claim-0-admissible). |
| statistically equivalent to preterm infants on suck rate and sucks per swallow (F-M2) | On the outcomes the protocol named in advance, the robots and the infants were shown to be *the same*, within a stated tolerance. See [Claim 2](#claim-2-equivalent). |
| within ±0.15 Hz and ±0.5 sucks per swallow | The tolerances (margins), which are also set in advance; "the same" means no more than 0.15 sucks per second apart in rate, and half a suck apart in sucks per swallow. |
| two one-sided tests, α = 0.05 | The statistics that show the difference is *small*. One test shows the robots are not too slow, the other that they are not too fast. |
| 20 robot individuals, 24 infants | 20 separate developmental runs of the controller, compared against the 24 infants in the original study. See [individuals](#individuals). |
| at the behavioral and physiological levels | How deep the claim goes in terms of abstraction layers - here we are discussing behavior and physiology, but we are not saying anything about, say, neurons, because no neural data was compared. See [levels](#observables-and-levels). |
| Compared with the DST sucking controller, Δelpd = 6.2 (SE 2.1) on held-out experiments | On experiments that neither controller was tuned on, the NGST controller predicted the infant data better than the [Dynamic Systems](./theories.md#t-m2-dynamic-systems-theory) controller. The advantage is about three standard errors, and Δelpd is above 4, the usual rule of thumb for a clear difference. See [Biological Plausibility](./biological-plausibility.md#claim-4-more-plausible-than). |

There are two important notes to understand about this definition of biological plausibility:

- **"No significant difference" is not the claim.** A test that fails to find a difference has
  not shown there is none: it may just have too few subjects. We claim
  [equivalence](#claim-2-equivalent), which has to be shown positively.
- **Plausibility is earned at the levels that were measured, and only there.** A model written in
  terms of ion channels is no more plausible than a more abstracted neuron firing rate model until
  it has been compared with data at the same level. See [levels](#observables-and-levels).

## Why Artie needs a method

To meet a finding, Artie is run through the experiment the infants were run through, and the two
are compared. The obvious way to report that - "we ran the robot and the infants through the
experiment and found no significant difference" - sounds like evidence. With small samples, which
is the normal case in infant research and certainly the case with one robot, it is closer to no
evidence at all. And a comparison whose details were chosen after seeing the data can be made to
say almost anything. The protocol fixes both: it asks for equivalence, shown positively, and it
declares every choice in advance.

It works by asking the same question a hypothesis test asks: *given the
data, what can we say about the difference between these two systems?* It is close in spirit to
Turner et al. (2017), who argue that a model which predicts behavior, but not the internal states
we can measure, should be rejected in favor of one that predicts both. It is also close to
Brain-Score (Schrimpf et al., 2020), which benchmarks vision models against behavioral and neural
data together.

## Definitions

### System, boundary, and substrate

The **system under study** is the part of the infant the mechanism claims to explain: for
example, the oral motor system's coordination of sucking and swallowing.

Its **boundary** is set by what crosses it in an experiment: the inputs the experimenter
controls (stimuli, a nipple's flow rate, a perturbation) and the outputs that are measured (sucks,
pressures, head turns, looking time). Everything inside the boundary is what the mechanism is
responsible for. Everything outside it is held as similar as practical between the infant and
Artie, and is listed as part of the [protocol](#the-protocol), since it is where the
two set-ups can differ without the mechanism being at fault.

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

*The same inputs go into the infant and into Artie, and the same outputs are measured from both.
The dashed boxes are the boundary: what happens inside them is the mechanism's responsibility.
Differences outside them are differences in the set-up, so the protocol keeps them as alike as it
can and records them.*

The **substrate** is what the mechanism runs on: the physical robot (*in robo*) or a simulation
(*in silico*). It is part of the boundary statement.

### Observables and levels

An **observable** is anything measured at the boundary or inside it. Every observable is tagged
with the **level** it measures:

| Level | Measures | Examples |
|---|---|---|
| **B** - Behavior | What the whole organism does | Looking time, head turn, suck rate, which stimulus is preferred |
| **P** - Physiology | How the body does it | Intraoral pressure, tongue kinematics, breathing/swallow timing, muscle activation (EMG) |
| **N** - Neural systems | What populations of neurons do | EEG/MEG, fMRI, population firing |
| **C** - Cellular | What single cells do | Spike times, membrane potential |
| **M** - Molecular | What happens below the cell | Receptor kinetics, channel conductances |

A mechanism has a **claimed level**: the deepest level its state variables are written at.
It also has a **verified level** for each experiment: the levels at which it has been shown
equivalent to the human data. **Plausibility is credited at verified levels only.**

Making a mechanism more biologically plausible means passing equivalence tests on observables at more levels.
Making it more explanatory means passing them on more experiments.

### Experiments and the benchmark

An **experiment** is a [finding](../requirements/research/README.md) made testable: its
paradigm, the stimuli, the measurement procedure, the exclusion rules, and the **primary
outcome**, the statistic the human study reports (for example, a mean increase in sucking rate
during novel stimuli, compared with baseline). A finding becomes an experiment once its
**Paradigm** and **Reproduced when** fields are filled in, *and* the human data is recorded
quantitatively: at minimum the statistic, its spread, and the number of subjects, and
ideally the individual subjects' data.

A **benchmark** is a versioned list of experiments. Every plausibility result names the
benchmark version it was computed against, since adding an experiment can change the result.

Experiments, benchmarks and the machine-readable half of each [protocol](#the-protocol) are kept
as versioned code and instructions in [ArtieExperiments](https://github.com/ArtieBots/ArtieExperiments),
so that they can be found, reused by later projects, and re-run on the same Artie a publication
reported on. Each run produces a **result bundle** that pins the release manifest, the hardware
manifest, the protocol, the benchmark and every experiment version. Its
[specification](https://github.com/ArtieBots/ArtieExperiments/blob/main/docs/specifications/Experiments.md)
gives the formats and the versioning rules.

### Mechanism, implementation, and free choices

A **mechanism** is a set of inputs, state variables, parameters, and rules for updating the
state, which unambiguously produces every observable it is tested on. A **theory** (`T-…`) is
usually less specific than that. Turning a theory into a mechanism requires **free choices**:
values and details the theory doesn't specify. Every free choice is listed in the protocol, for
two reasons:

- Finding where a theory is underspecified is a result in its own right.
- If the mechanism fails, the failure says something about the theory only if it cannot be
  blamed on a free choice. That has to be argued, and the list is where the argument starts.

A **free parameter** is a free choice that is tuned to data. Each one is listed with the
experiments it was tuned on.

### Individuals

An **individual** is one independent realization of the system under study:

- **Human:** one subject.
- **Artie:** one complete developmental run from the declared initial state (for example, a
  controller learning to suck from scratch), with its own random seed and, where the protocol
  calls for it, its own draw of the parameters that represent individual differences.

Testing the same trained controller ten times gives ten *measurements of one individual*, not ten
individuals. Treating them as ten would be pseudoreplication (Hurlbert, 1984), and it would
make every comparison look more certain than it is. Repeated measurements are averaged within
the individual, or modeled as repeated measures, exactly as the human study treats repeated
trials of the same infant.

Physical robots are scarce, so a robot "individual" can be a re-run of development on the same
hardware, provided the learned state is reset. Hardware differences between physical robots, and
wear on one robot over time, are recorded, since they are an extra source of variation that
infants don't have.

## The claims

The method makes claims in a fixed order. Each claim needs the ones before it.

| Claim | Statement | Test |
|---|---|---|
| **0. Admissible** | The mechanism breaks no hard biological constraint | The constraint ledger |
| **1. Reproduces** | The mechanism shows the effect the finding reports | The finding's **Reproduced when** criterion |
| **2. Equivalent** | The mechanism's primary outcome is within ±Δ of the humans' | Two one-sided tests |
| **3. Generalizes** | Claims 1 and 2 hold on experiments the mechanism was not tuned on | The calibration/test split |
| **4. More plausible than** | Mechanism *A* predicts held-out human data better than *B* | Δelpd and its standard error: see [Biological Plausibility](./biological-plausibility.md#claim-4-more-plausible-than) |

### Claim 0: Admissible

Each project keeps a **constraint ledger**: known facts about the biology that a mechanism must
not violate. Each entry has a statement, a source, and whether it is **hard** (a violation rules
the mechanism out as an explanation) or **soft** (a violation is reported, and counts against the
mechanism in discussion, but doesn't rule it out). Some examples:

- *Hard:* the control signal cannot use information the infant cannot sense; firing rates cannot
  be negative; conduction and reaction delays are no shorter than measured.
- *Soft:* neurons don't change sign (Dale's law); learning does not transport weights backwards
  through the network; energy use is within a plausible budget.

The ledger is where the subjective part of judging plausibility lives. Writing it down
lets it be argued with. A mechanism that breaks a hard constraint can still be good
engineering, and Artie may still use it, but it is not reported as biologically plausible.

### Claim 1: Reproduces

The mechanism, run through the experiment, shows the effect in the human study: the same
direction, significant by the same test the human study used, at the same developmental stage.
This is the AND of the three criteria in the
[research requirements](../requirements/research/README.md#research-requirements): the same
behavior, the same developmental stage, and the same kind of paradigm.

### Claim 2: Equivalent

This is the claim behind "we ran the same experiment on infants and on the robot and saw no
difference". It is made with an **equivalence test**: the two one-sided tests procedure (TOST;
Schuirmann, 1987; Lakens, 2017).

For a primary outcome with human mean μ<sub>H</sub> and robot mean μ<sub>R</sub>, let
*d* = μ<sub>R</sub> − μ<sub>H</sub>, and let Δ > 0 be the **equivalence margin**: the largest
difference we would consider negligible, declared before the robot is run. Test two null
hypotheses:

- H<sub>01</sub>: *d* ≤ −Δ (the robot is meaningfully lower)
- H<sub>02</sub>: *d* ≥ +Δ (the robot is meaningfully higher)

Each is tested with a one-sided Welch *t*-test (Welch, because the robot and human variances
need not match). If **both** are rejected at level α, the robot is declared equivalent within
±Δ. This is the same as saying the 90% confidence interval for *d* (for α = 0.05) lies entirely
inside (−Δ, +Δ). Only the published mean, standard deviation, and *n* for the human group are
needed, so the test works with most published infant studies. Lakens, Scheel, and Isager (2018)
is a practical tutorial, including how to plan the number of individuals.

Every equivalence test ends in one of three results, and all three are reported:

| Result | Meaning | What to do |
|---|---|---|
| **Equivalent** | Both one-sided tests reject: the difference is shown to be smaller than Δ | Claim 2 holds for this outcome |
| **Different** | The confidence interval lies entirely outside ±Δ: the difference is shown to be larger than Δ | The mechanism fails this outcome |
| **Inconclusive** | Anything else, including "no significant difference" with a wide interval, and a significant difference whose interval still overlaps ±Δ | More individuals are needed. Report the interval, and make no claim |

A difference can also be both significant and negligible: the interval excludes zero but lies inside ±Δ.
That still counts as equivalent. It is common with large samples, and is the reason Δ exists.

#### Choosing the margin Δ

Δ makes or breaks Claim 2. Too wide, and anything is equivalent. Too narrow, and nothing is.
It is declared in the protocol, before any robot data exists, from the first of these that
is available:

1. **Between-study variation in the human effect.** If the finding has been replicated, the
   spread of the effect across studies (for example, τ from a meta-analysis) is how much humans
   themselves differ from study to study. A mechanism that lands within that spread is as close
   to the infants as a new infant study would be expected to be.
2. **The "small telescopes" margin** (Simonsohn, 2015): the effect size the original study had
   33% power to detect. A difference smaller than this could not have been detected reliably by
   the study that produced the finding.
3. **A justified smallest effect of interest**, argued from the domain: for example, a difference
   in suck rate too small to matter for feeding.

Margins can be in raw units, if the robot's measure and the infants' share units, or
standardized (as a fraction of the human standard deviation) if they don't. The choice is
declared along with Δ.

#### Primary outcomes and measurement mappings

The primary outcome is the statistic the human study reports, computed the same way, with the
same exclusion rules. When the robot's sensor is not the instrument the human study used (a
pressure transducer in the robot's mouth against one in a bottle nipple, say), the protocol
declares a **measurement mapping** from the robot's data to the human measure. A mapping with any
parameter fitted to the human data counts as a free parameter.

Equivalence of means is the default. Where individual differences are part of the finding, the
protocol can add an equivalence test on spread (for example, on the log ratio of standard
deviations).

#### When there are only a few robot individuals

With one or two robot individuals, TOST has almost no power. The fallback is to treat each
robot individual as a single case and compare it with the human sample using the
Crawford–Howell test (Crawford & Howell, 1998). That test asks whether the case is abnormal
relative to a small control sample. Report the estimated percentile of the robot among the infants, with its
interval (Crawford & Garthwaite, 2002).

This supports a weaker claim, **within the human range**, and it must be worded that way. It
is not equivalence. It is useful early in a project, and to decide whether it is worth running
enough individuals for Claim 2.

#### Developmental trajectories

Many findings are about change over time: F-M2's coordination *maturing* over sessions, for
example. For these, the primary outcomes are the parameters of the trajectory (its starting
level, its rate of change, where it levels off), estimated per individual or with a mixed-effects
model, and each parameter gets its own equivalence test. This needs a **time mapping** from robot
time (sessions, hours of experience) to infant age, declared in the protocol. A time mapping fitted
to the human trajectory is a free parameter, and it is a powerful one, so it should be fitted on
calibration experiments only.

#### Many outcomes and many experiments

A claim that a mechanism is equivalent on *all* of a set of outcomes is an intersection–union
test (Berger, 1982): it holds only if every individual test passes at α, and **no multiplicity
correction is needed**. The claim is already conservative, because every test has to pass.

A claim that a mechanism is equivalent on *some* of them (for example, reporting which of ten
outcomes passed) does need a correction. Use Holm's procedure across the outcomes reported.

### Claim 3: Generalizes

A mechanism designed to reproduce experiment X that turns out also to reproduce Y and Z is far
more convincing than one fitted to X, Y, and Z. To make that a claim, the protocol splits the benchmark into:

- **Calibration experiments**, which free parameters may be tuned on, and
- **Test experiments**, which nothing may be tuned on, and which are run once, after the
  mechanism is frozen.

Claim 3 is Claims 1 and 2 on the test experiments. A result on a calibration experiment shows the
mechanism *can* fit. It is reported, but marked as calibration.

For a mechanism that is cheap to run (in simulation, usually), the split can be replaced with
leave-one-experiment-out cross-validation: tune on all but one experiment, test on that one, and
repeat for each. On the robot, where every run costs hardware time and wear, a single declared
split is the default.

## The protocol

Everything above that is "declared" is declared in a **plausibility protocol**, written and
committed before any robot data is collected for the test experiments. This is what makes the
results trustworthy, and it is the same discipline as a registered report. For a project, the
protocol lives in the project's verification appendix (see
[P1, Appendix 1](./projects/P1-oral-cavity.md#appendix-1-verification-methodologies)). It contains:

- [ ] The system under study, its boundary, and the substrate
- [ ] The benchmark version, and the split into calibration and test experiments
- [ ] For each experiment: the primary outcomes, their levels, the measurement mapping, the
      exclusion rules, and any deviations from the human paradigm
- [ ] For each primary outcome: Δ, how it was chosen, and whether it is raw or standardized
- [ ] α (default 0.05) and which claims will use multiplicity corrections
- [ ] What counts as an individual, how many individuals will be run, and why that many (an
      equivalence power analysis, using the human standard deviation and Δ)
- [ ] The time mapping, for developmental findings
- [ ] The constraint ledger
- [ ] The theory being implemented, the free choices, and the free parameters with their ranges
- [ ] The competing mechanisms, and the null and ceiling for each experiment (see [Biological Plausibility](./biological-plausibility.md))
- [ ] What happens to an individual whose run fails for engineering reasons (a torn tongue,
      a crashed driver): the rule for excluding it, decided in advance

Changes to a protocol after data collection starts are allowed, but they are committed as changes,
with the reason, and the results report them.

## Reporting: the plausibility profile

A plausibility result is a profile, not a single number. For each mechanism:

| Section | Contents |
|---|---|
| **Protocol** | Its ID, the benchmark version, the substrate, the number of individuals |
| **Admissibility** | Constraint ledger results: hard violations (must be none), soft violations |
| **Per experiment** | Calibration or test; Claim 1 result; for each primary outcome its level, Δ, *d* with 90% CI, and the equivalence result; the normalized score [*s<sub>e</sub>*](./biological-plausibility.md#a-normalized-score-per-experiment) |
| **Coverage** | For each level B/P/N/C/M, the experiments passed, failed, inconclusive, and not runnable |
| **Free choices** | Free choices and free parameters, with what each was tuned on; robustness |
| **Comparisons** | Δelpd and SE against each competing mechanism, on the shared test experiments (see [Biological Plausibility](./biological-plausibility.md)) |

## Interpreting the outcome

Running the same experiment on infants and on Artie has four possible outcomes with respect to
the theory being tested:

| Human data supports the theory's prediction | Artie supports it | Interpretation |
|---|---|---|
| Yes | Yes | The best case. If Claims 0–3 hold, the mechanism is plausible at the verified levels. Next, extend it: more ages, more modalities, or deeper levels. |
| Yes | No | The theory may be right but the mechanism is wrong. Most often, a free choice is to blame and the theory is underspecified there. Worth publishing as a negative result, which is another reason to register the protocol. |
| No | Yes | The mechanism (and possibly the theory) is too simple: something in the real infant is missing from it. Rare, unless the human study is run alongside Artie's. |
| No | No | The theory fails on this experiment. Check first that the implementation meets every assumption the theory makes about infants, because "your robot can't do it" is not the same as "an infant doesn't". |

## A worked example

*The numbers here are invented to show how the method works. They are not from any study.*

Suppose a mechanism for sucking is tested on one primary outcome of a feeding finding: mean
suck rate during nutritive sucking, at level B. The human study reports 1.10 Hz (SD 0.20,
*n* = 24). Before running anything, the protocol sets Δ = 0.15 Hz, from the spread of suck rates
across replications.

**With 8 robot individuals** (mean 1.05 Hz, SD 0.18): *d* = −0.05 Hz. The two-sided test gives
*p* = 0.52: no significant difference. The 90% CI for *d* is (−0.184, 0.084), which crosses
−0.15. The lower one-sided test gives *p* = 0.104. **Inconclusive.** Under the loose definition
this would have been reported as "no difference from infants". Under this method, it isn't a claim.

**With 20 robot individuals** (same mean and SD): the 90% CI is (−0.146, 0.046), inside ±0.15.
Both one-sided tests reject (*p* = 0.044 and *p* < 0.001). **Equivalent within ±0.15 Hz.** If this
was a test experiment, and the ledger is clean, the report reads:

> Under protocol P1-BP1 (benchmark v1), the *T-M3* sucking controller is admissible, and is
> statistically equivalent to preterm infants in nutritive suck rate within ±0.15 Hz (TOST,
> α = 0.05; 20 robot individuals, 24 infants), at the behavioral level.

**With a single robot individual** at 1.05 Hz, the Crawford–Howell test gives *t* = −0.25
(*p* = 0.81), and the robot sits at an estimated 40th percentile of the infants. This supports
"within the human range" and no more.

## What this method does not do

- **It does not prove a mechanism is how infants work.** Equivalence on every experiment we have
  means no experiment we have can tell the two apart. Two mechanisms that remain equivalent on
  everything are, at those levels, equally good explanations. Telling them apart requires a new
  experiment where they differ, which is itself a useful thing for the method to point to.
- **It does not remove judgment.** Judgment goes into Δ, the constraint ledger, and the choice of
  experiments. The method makes those judgments explicit, declared in advance, and open to
  argument.
- **It is limited by the human data.** Infant data below level P is scarce, so most Artie
  results will be verified at B and P only. The profile says so plainly, rather than implying
  more.

## References

Entries are in [references.bib](./references.bib).

- Berger, R. L. (1982). Multiparameter hypothesis testing and acceptance sampling. *Technometrics*. DOI [10.1080/00401706.1982.10487790](https://doi.org/10.1080/00401706.1982.10487790) (`berger-multiparameter`)
- Crawford, J. R., & Garthwaite, P. H. (2002). Investigation of the single case in neuropsychology: confidence limits on the abnormality of test scores and test score differences. *Neuropsychologia*. DOI [10.1016/S0028-3932(01)00224-X](https://doi.org/10.1016/S0028-3932(01)00224-X) (`crawford-singlecase`)
- Crawford, J. R., & Howell, D. C. (1998). Comparing an individual's test score against norms derived from small samples. *The Clinical Neuropsychologist*. DOI [10.1076/clin.12.4.482.7241](https://doi.org/10.1076/clin.12.4.482.7241) (`crawford-comparing`)
- Hurlbert, S. H. (1984). Pseudoreplication and the design of ecological field experiments. *Ecological Monographs*. DOI [10.2307/1942661](https://doi.org/10.2307/1942661) (`hurlbert-pseudoreplication`)
- Lakens, D. (2017). Equivalence tests: A practical primer for *t* tests, correlations, and meta-analyses. *Social Psychological and Personality Science*. DOI [10.1177/1948550617697177](https://doi.org/10.1177/1948550617697177) (`lakens-equivalence`)
- Lakens, D., Scheel, A. M., & Isager, P. M. (2018). Equivalence testing for psychological research: A tutorial. *Advances in Methods and Practices in Psychological Science*. DOI [10.1177/2515245918770963](https://doi.org/10.1177/2515245918770963) (`lakens-tutorial`)
- Schrimpf, M., et al. (2020). Integrative benchmarking to advance neurally mechanistic models of human intelligence. *Neuron*. DOI [10.1016/j.neuron.2020.07.040](https://doi.org/10.1016/j.neuron.2020.07.040) (`schrimpf-integrative`)
- Schuirmann, D. J. (1987). A comparison of the two one-sided tests procedure and the power approach for assessing the equivalence of average bioavailability. *Journal of Pharmacokinetics and Biopharmaceutics*. DOI [10.1007/BF01068419](https://doi.org/10.1007/BF01068419) (`schuirmann-tost`)
- Simonsohn, U. (2015). Small telescopes: Detectability and the evaluation of replication results. *Psychological Science*. DOI [10.1177/0956797614567341](https://doi.org/10.1177/0956797614567341) (`simonsohn-telescopes`)
- Turner, B. M., et al. (2017). Approaches to analysis in model-based cognitive neuroscience. *Journal of Mathematical Psychology*. DOI [10.1016/j.jmp.2016.01.001](https://doi.org/10.1016/j.jmp.2016.01.001) (`turner-approaches`)
