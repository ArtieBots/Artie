# Research Process

[Back to Research Requirements](../requirements/research/README.md) | [Forward to Research Glossary](./research-glossary.md) | [Research plan](./README.md)

The Artie Project follows an unusual research methodology. We take a developmental milestone (a *finding*) from the [timeline of human development](../requirements/research/README.md#timeline), extend the reference robot's capabilities so that it is physically capable of meeting that milestone, and then we implement several possible mechanisms for the emergence and control of that milestone, based on theories from the literature. We formalize this methodology in this documentation.

> Please note! While we attempt to be prescriptive in this documentation, each project is its own beast and requires the experimenter to make decisions about what is the most reasonable statistic to report, the most reasonable methodology to follow, etc. Anything written here that requires a specific statistical test or procedure should be taken as the default, and deviations should be thought through and justified.

## The Process

The typical research process for Artie looks like this:

```mermaid
flowchart TD
    F["<b>1. Pick a finding</b><br/>a milestone from the timeline<br/><i>e.g. F-M2: sucking,<br/>swallowing and breathing</i>"]
    E["<b>2. Extend the robot</b><br/>until it can physically<br/>meet the milestone<br/><i>e.g. P1's oral cavity</i>"]
    MA["<b>3. Mechanism A</b><br/>from one theory<br/><i>e.g. T-M2</i>"]
    MB["<b>3. Mechanism B</b><br/>from another theory<br/><i>e.g. T-M3</i>"]
    MC["<b>3. Mechanism C</b><br/>from a third theory<br/><i>e.g. T-M4</i>"]
    P["<b>4. Freeze the protocol</b><br/>experiments, margins,<br/>individuals, constraints:<br/>all before any data"]
    R["<b>5. Run the experiments</b><br/>every mechanism,<br/>many individuals,<br/>the infants' paradigms"]
    C{{"<b>6. Test Claims 0-3</b><br/>admissible? reproduces?<br/>equivalent? generalizes?"}}
    S["<b>7. Compare mechanisms</b><br/>the plausibility score<br/>(Claim 4)"]
    REP["<b>8. Report</b><br/>plausibility profile,<br/>result bundle, publication"]

    F --> E
    E --> MA & MB & MC
    MA & MB & MC --> P
    P --> R --> C
    C -- "admissible mechanisms" --> S --> REP
    C -. "inadmissible: reported,<br/>not compared" .-> REP
```

*Steps 1-3 are [the research plan](./README.md) and the project's engineering. Steps 4-8 are described here and in the [research outcomes](./research-outcomes.md) document: [the protocol](#the-process), [the claims](#the-claims), the [plausibility score](./research-outcomes.md#claim-4-more-plausible-than), and the [plausibility profile](#reporting-the-plausibility-profile).*


1. Pick a *finding*.
2. Extend the reference Artie to be physically capable of that finding.
3. Implement *mechanisms* based on *theories* of how the finding might work.
> See the [definition section](./research-glossary.md#mechanism-implementation-and-free-choices) for our technical definition of mechanism and theory.
4. Design, register, and freeze the experimental procedure.
5. Run the finding's experimental procedure on Artie while he uses each implemented mechanism in turn.
6. Test the claims your registered procedure was hoping to make (compare the results against the finding's results in the literature to see how close the robot's results are to the humans').
7. Compare how well each implemented mechanism matches the human data.
8. Write the report.

The Artie protocol is a formalized way of adhering to this process. This process is mostly handled by the concept of a *[research project](./projects/README.md)*. A **plausibility protocol** is written (before any robot data is collected) in the *project's* appendices (see [P1, Appendix 1](./projects/P1-oral-cavity.md#appendix-1-verification-methodologies)). It contains all of the following (with most items defined later in this documentation):

- [ ] The [*system under study*, its *boundary*, and the *substrate*](./research-glossary.md#system-boundary-and-substrate)
- [ ] The [*benchmark*](./research-glossary.md#experiments-and-the-benchmark) version, and the split into [calibration and test experiments](./research-outcomes.md#claim-3-generalizes) (if a hold-out split is being used)
- [ ] For each [*experiment*](./research-glossary.md#experiments-and-the-benchmark): the *primary outcomes*, their [*levels*](./research-glossary.md#observables-and-level-of-abstraction), the [*measurement mapping*](./research-outcomes.md#primary-outcomes-and-measurement-mappings), the *exclusion rules*, and any deviations from the human paradigm
- [ ] For each *primary outcome*: Δ ([discussed below](./research-outcomes.md#choosing-the-margin-δ)), how it was chosen, and whether it is raw or standardized
- [ ] α (default 0.05) and which claims will use [multiplicity corrections](./research-outcomes.md#many-outcomes-and-many-experiments)
- [ ] What counts as an [*individual*](./research-glossary.md#individuals), how many individuals will be run, and why that many (an equivalence power analysis, using the human standard deviation and Δ; see [Claim 2](./research-outcomes.md#claim-2-equivalent))
- [ ] The *time mapping*, for developmental findings ([discussed below](./research-outcomes.md#developmental-trajectories))
- [ ] The [constraint ledger](./research-outcomes.md#claim-0-admissible)
- [ ] A description of the [*mechanisms*](./research-glossary.md#mechanism-implementation-and-free-choices): the [*theory*](./theories.md) being implemented, the *free choices*, and the *free parameters* with their ranges
- [ ] For each experiment, the two reference points the [plausibility score](./research-outcomes.md#a-normalized-score-per-experiment) is scaled between: the **null** (a stand-in mechanism in which the manipulation has no effect, scoring 0) and the **ceiling** (how well a new human study would predict this one, scoring 1). Only needed if mechanisms will be compared (Claim 4)
- [ ] What happens to an individual whose run fails for engineering reasons (a torn tongue, a crashed driver)?

Changes to a protocol after data collection starts are allowed, but they *must* be committed as changes, with the reason, and the results must report and explain them. By freezing the protocol ahead of time, you follow the same logic as a registered report, and you might even have registered for one. Changes to the protocol after that should be taken seriously.

## The claims

A formal way to report an Artie experiment will often look like this:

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
| Under protocol P1-BP1 (benchmark v1) | The fixed test plan for [P1](./projects/P1-oral-cavity.md#p1-bp1-plausibility-protocol-for-f-m2), written before any data was collected, run against version 1 of the list of experiments. A later version with (say) more experiments could change the result. |
| the NGST sucking controller (implementing theory T-M3) | the *mechanism* being judged: one specific controller, built according to [Neuronal Group Selection Theory](./theories.md#t-m3-neuronal-group-selection-theory). |
| is admissible | Its design breaks none of the known hard biological constraints - for example, it gets no more feeding practice than an infant would. See [Claim 0](./research-outcomes.md#claim-0-admissible) below. |
| statistically equivalent to preterm infants on suck rate and sucks per swallow (F-M2) | On the outcomes the protocol named in advance, the robots and the infants were shown to be *the same*, within a stated tolerance. See [Claim 2](./research-outcomes.md#claim-2-equivalent). |
| within ±0.15 Hz and ±0.5 sucks per swallow | The tolerances (margins), which are also set in advance; "the same" means no more than 0.15 sucks per second apart in rate, and half a suck apart in sucks per swallow. |
| two one-sided tests, α = 0.05 | The statistics that show the difference is *small*. One test shows the robots are not too slow, the other that they are not too fast. |
| 20 robot individuals, 24 infants | 20 separate developmental runs of the controller, compared against the 24 infants in the original study. See [individuals](./research-glossary.md#individuals). |
| at the behavioral and physiological levels | How deep the claim goes in terms of abstraction layers - here we are discussing behavior and physiology, but we are not saying anything about, say, neurons, because no neural data was compared. See [levels](./research-glossary.md#observables-and-level-of-abstraction). |
| Compared with the DST sucking controller, Δelpd = 6.2 (SE 2.1) on held-out experiments | On experiments that neither controller was tuned on, the NGST controller predicted the infant data better than the [Dynamic Systems](./theories.md#t-m2-dynamic-systems-theory) controller. The advantage is about three standard errors, and Δelpd is above 4, the usual rule of thumb for a clear difference. See [Claim 4](./research-outcomes.md#claim-4-more-plausible-than). |

## Reporting: the plausibility profile

A plausibility result is a profile, not a single number. For each *mechanism*:

| Section | Contents |
|---|---|
| **Protocol** | Its ID, the *benchmark* version, the *substrate*, the number of individuals |
| **Admissibility** | *Constraint ledger* results: hard violations (must be none), soft violations |
| **Per experiment** | Calibration or test; Claim 1 result; for each primary outcome its level, Δ, *d* with 90% CI, and the equivalence result; the normalized score [*s<sub>e</sub>*](./research-outcomes.md#a-normalized-score-per-experiment) |
| **Coverage** | For each *abstraction level* B/P/N/C/M, the experiments passed, failed, inconclusive, and not runnable |
| **Free choices** | *Free choices* and *free parameters*, with what each was tuned on; robustness |
| **Comparisons** | Δelpd and SE against each competing *mechanism*, on the shared test experiments (see [Claim 4](./research-outcomes.md#claim-4-more-plausible-than)) |

## A worked example

*The numbers here are invented to show how the method works. They are not from any study.*

Suppose a *mechanism* for sucking is tested on one *primary outcome* of a feeding *finding*: mean suck rate during nutritive sucking, at *level B (behavioral)*. The human study reports 1.10 Hz (SD 0.20, *n* = 24). Before running anything, the protocol sets Δ = 0.15 Hz, taken from the spread of suck rates across replications of this finding in the literature.

**With 8 robot individuals** (mean 1.05 Hz, SD 0.18): *d* = −0.05 Hz. The two-sided test gives *p* = 0.52: no significant difference. The 90% CI for *d* is (−0.184, 0.084), which crosses −0.15. The lower one-sided test gives *p* = 0.104. **Inconclusive.**

**With 20 robot individuals** (same mean and SD): the 90% CI is (−0.146, 0.046), inside ±0.15. Both one-sided tests reject (*p* = 0.044 and *p* < 0.001). **Equivalent within ±0.15 Hz.** If this was a test experiment, and the ledger is clean, the report can read:

> Under protocol P1-BP1 (benchmark v1), the *T-M3* sucking controller is admissible, and is statistically equivalent to preterm infants in nutritive suck rate within ±0.15 Hz (TOST, α = 0.05; 20 robot individuals, 24 infants), at the behavioral level.

**With a single robot individual** at 1.05 Hz, the Crawford–Howell test gives *t* = −0.25 (*p* = 0.81), and the robot sits at an estimated 40th percentile of the infants. This supports "within the human range" and no more.

## What this method does not do

- **It does not prove a mechanism is how infants work.** Equivalence on every experiment we have means no experiment we have can tell the humans apart from Artie. This provides good supporting evidence for a theory, but it doesn't prove it. If you want to narrow things down even further, try specifying the mechanism at a lower level of abstraction.
- **It is limited by the human data.** Infant data below level P (physiology) is scarce, though there's a fair bit of data that can be reasonably extended to infants from a more general biology domain at lower levels. Hence, the Artie Project is best suited for higher levels of abstraction, at least for now.

## References

Entries are in [references.bib](./references.bib).

- Barnett, L., & Seth, A. K. (2023). Dynamical independence: Discovering emergent macroscopic processes in complex dynamical systems. *Physical Review E*. DOI [10.1103/PhysRevE.108.014304](https://doi.org/10.1103/PhysRevE.108.014304) (`barnett-dynamical`)
- Berger, R. L. (1982). Multiparameter hypothesis testing and acceptance sampling. *Technometrics*. DOI [10.1080/00401706.1982.10487790](https://doi.org/10.1080/00401706.1982.10487790) (`berger-multiparameter`)
- Crawford, J. R., & Garthwaite, P. H. (2002). Investigation of the single case in neuropsychology: confidence limits on the abnormality of test scores and test score differences. *Neuropsychologia*. DOI [10.1016/S0028-3932(01)00224-X](https://doi.org/10.1016/S0028-3932(01)00224-X) (`crawford-singlecase`)
- Crawford, J. R., & Howell, D. C. (1998). Comparing an individual's test score against norms derived from small samples. *The Clinical Neuropsychologist*. DOI [10.1076/clin.12.4.482.7241](https://doi.org/10.1076/clin.12.4.482.7241) (`crawford-comparing`)
- Hoel, E. P., Albantakis, L., & Tononi, G. (2013). Quantifying causal emergence shows that macro can beat micro. *Proceedings of the National Academy of Sciences*. DOI [10.1073/pnas.1314922110](https://doi.org/10.1073/pnas.1314922110) (`hoel-causal`)
- Holm, S. (1979). A simple sequentially rejective multiple test procedure. *Scandinavian Journal of Statistics*, 6(2), 65-70. No DOI: [JSTOR 4615733](https://www.jstor.org/stable/4615733) (`holm-sequential`)
- Hurlbert, S. H. (1984). Pseudoreplication and the design of ecological field experiments. *Ecological Monographs*. DOI [10.2307/1942661](https://doi.org/10.2307/1942661) (`hurlbert-pseudoreplication`)
- Lakens, D. (2017). Equivalence tests: A practical primer for *t* tests, correlations, and meta-analyses. *Social Psychological and Personality Science*. DOI [10.1177/1948550617697177](https://doi.org/10.1177/1948550617697177) (`lakens-equivalence`)
- Lakens, D., Scheel, A. M., & Isager, P. M. (2018). Equivalence testing for psychological research: A tutorial. *Advances in Methods and Practices in Psychological Science*. DOI [10.1177/2515245918770963](https://doi.org/10.1177/2515245918770963) (`lakens-tutorial`)
- Rosas, F. E., et al. (2020). Reconciling emergences: An information-theoretic approach to identify causal emergence in multivariate data. *PLOS Computational Biology*. DOI [10.1371/journal.pcbi.1008289](https://doi.org/10.1371/journal.pcbi.1008289) (`rosas-reconciling`)
- Schrimpf, M., et al. (2020). Integrative benchmarking to advance neurally mechanistic models of human intelligence. *Neuron*. DOI [10.1016/j.neuron.2020.07.040](https://doi.org/10.1016/j.neuron.2020.07.040) (`schrimpf-integrative`)
- Schuirmann, D. J. (1987). A comparison of the two one-sided tests procedure and the power approach for assessing the equivalence of average bioavailability. *Journal of Pharmacokinetics and Biopharmaceutics*. DOI [10.1007/BF01068419](https://doi.org/10.1007/BF01068419) (`schuirmann-tost`)
- Simonsohn, U. (2015). Small telescopes: Detectability and the evaluation of replication results. *Psychological Science*. DOI [10.1177/0956797614567341](https://doi.org/10.1177/0956797614567341) (`simonsohn-telescopes`)
- Turner, B. M., et al. (2017). Approaches to analysis in model-based cognitive neuroscience. *Journal of Mathematical Psychology*. DOI [10.1016/j.jmp.2016.01.001](https://doi.org/10.1016/j.jmp.2016.01.001) (`turner-approaches`)

[Back to Research Requirements](../requirements/research/README.md) | [Forward to Research Glossary](./research-glossary.md) | [Research plan](./README.md)
