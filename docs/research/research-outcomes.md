# Research Outcomes

[Back to Research Glossary](./research-glossary.md) | [Forward to Research Projects](./projects/README.md) | [Research plan](./README.md)

There are broadly three types of research outcomes you can shoot for while executing an Artie *project*:

1. **An engineering result**: You designed a new robotics component that is more reliable, easier to produce, and cheaper than previous options; perhaps you implemented an algorithm that is novel and state of the art in its domain; maybe you improved upon the previous standard way of building something. All of these are publishable results. We don't typically *expect* them, but we are pleasantly surprised by them! They typically fall out of doing the project, though you may have a suspicion ahead of time that you might end up with one while implementing the project's engineering phase.
1. **A finding result**: These are the results we expect, and they come broadly in three flavors:
    a. Artie now reproduces a *finding*. That's good progress on the robot, and *may* be publishable in its own right, but unlikely. You probably need to go further.
    b. Artie is now *statistically equivalent* to a human population with respect to the finding (at least, at some *level of abstraction*). This is a valuable research result: it provides supporting evidence for whatever theory you used to create the *mechanism* you tested.
    c. The mechanism you implemented not only makes Artie statistically equivalent to the original finding's human sample, it also generalizes to a new experimental finding (a hold-out experiment). This is very valuable research: it provides strong evidence for the theory that produced this mechanism at this level of abstraction.
1. **An increase in biological plausibility**: A mechanism you implemented is more *biologically plausible* than ones previously implemented for this finding, while maintaining the same statistical equivalence (or better). This finding means that the mechanism you implemented is more plausible than the ones that came before it. It guides further research efforts.

Let's discuss how you can go about achieving each of these research results, how to prove it, and how to record it in the Artie Project.

## Engineering Results

TODO

## Findings Results and Biological Plausibility

To report one of these types of results, you will be making some number of claims from the following table:

| Claim | Statement | Test | Depends on |
|---|---|---|---|
| **0. Admissible** | The mechanism breaks no hard biological constraint | The *constraint ledger* | Nothing |
| **1. Reproduces** | The mechanism shows the effect the finding reports | The finding's *Reproduced when* criterion | Claim 0 |
| **2. Equivalent** | The mechanism's primary outcome is within ±Δ of the humans' | Two one-sided tests | Claims 0 and 1 |
| **3. Generalizes** | Claims 1 and 2 hold on experiments the mechanism was not tuned on | The calibration/test split | Claims 0, 1, and 2 |
| **4. More plausible than** | Mechanism *A* predicts held-out human data better than *B* | Δelpd and its standard error: see [Claim 4](#claim-4-more-plausible-than) | Claims 0, 1, 2, and 3 |

Let's go through them one by one.

### Claim 0: Admissible

> A *mechanism* is **admissable** so long as it breaks no hard biological constraints.

Each project keeps a **constraint ledger**, which is a list of known facts about the biology that a mechanism must not violate. Each entry has a statement, a source, and whether it is:
  - **hard**: a violation rules the mechanism out as an explanation (biophysically impossible), or
  - **soft**: a violation is reported, and counts against the mechanism in discussion, but doesn't rule it out.

The ledger is where the subjective part of judging plausibility lives. Writing it down lets it be argued with, which is how the best science happens.

Note that a mechanism that breaks a hard constraint can still be good engineering, and Artie may still use it (until a better alternative is found), but it cannot be reported as *biologically plausible*. Also, claiming *reproduction*, *equivalence*, and *generalization* is possible for such a mechanism, but it is of little value in the Artie Project - we are trying to build a human, not a robot that looks like a human.

Something else to keep in mind (for all of these claims) is that a claim is only required to meet its criteria for the *level of abstraction* proposed for the *mechanism*. E.g., if you model neonatal feeding behaviors at the physiological level (*P*), you don't need to ensure that your mechanism contains an accurate simulation of neural tissue.

Wording a result that only achieves admissibility looks like this:

> Under protocol *X*, mechanism *M* (implementing theory *T-…*) is admissible: it breaks none of
> the *n* hard constraints in the project's constraint ledger. It breaks the soft constraints
> *\<list\>* (or: none).

For example, with invented details:

> Under protocol P1-BP1, the NGST sucking controller (implementing theory T-M3) is admissible: it
> breaks none of the 9 hard constraints in P1's constraint ledger. It breaks one soft constraint:
> it reads intraoral pressure directly from a sensor, which infants can only sense indirectly.

Admissibility is rarely a result on its own. It is the entry ticket for every other claim, so it
is usually the first clause of a longer one, as in the examples below. Every soft constraint the
mechanism breaks is listed, even when it doesn't matter to the claim.

### Claim 1: Reproduces

> A *mechanism* **reproduces** a *finding* if, when run through that finding's experimental procedure, it shows the same effect as seen in the human study.

If you run Artie through a *finding*'s experimental procedure and find that the procedure produces the same effect as seen in the *finding* - significant by the same test, in the same direction, at the same developmental stage - then you have *reproduced* that finding.

This technically meets the research requirement of that developmental milestone, but leaves room for further refinement.

Wording a result that achieves reproduction of a finding looks like this:

> Under protocol *X*, mechanism *M* (implementing theory *T-…*) is admissible, and reproduces
> *\<finding F-…\>*: like *\<population\>*, it shows *\<the effect\>* (*\<the finding's
> test and its result\>*, *n* robot individuals), at *\<the developmental stage, or the time
> mapping\>*.

For example, with invented numbers:

> Under protocol P1-BP1, the NGST sucking controller (implementing theory T-M3) is admissible,
> and reproduces F-M2: like preterm infants, its sucks per swallow fall over successive feeding
> sessions (linear trend over sessions, the original study's test: *t*(19) = 4.1, *p* < .001;
> 20 robot individuals), over sessions mapped to 32-40 weeks PMA.

Note what this does not say: nothing about how *close* the robots' numbers are to the infants'.
The robots could suck twice as fast as any infant and still reproduce the finding.

### Claim 2: Equivalent

> A *mechanism* is **equivalent** to a human with respect to a particular *finding* if it *reproduces* that finding and that reproduction is *statistically equivalent* to the human population.

This is the claim behind "we ran the same experiment on infants and on the robot and saw no difference". It is more stringent than "reproduces" because it requires not just the same finding, but also that, looking at the data, you wouldn't be able to tell which of the samples was a robot in the experiment, and which was one of the human participants.

For example, take a look at this made up data:

![Made-up data in two separate clusters, both above the no-effect line](../assets/research/claim2-not-equivalent.svg)

*Each point is one individual, robot or human (they are deliberately drawn the same): its suck rate at baseline, against its suck rate during a novel stimulus. Points above the dashed line suck faster during the novel stimulus, which is the finding's effect.*

Obviously, there are two clusters. If you were told that robots took part in this experiment and humans took part, you may not know which was which, but you could guess that one cluster belonged to the robot individuals and one cluster belonged to the humans. In this case, the robot population has *reproduced* the same finding as the human population, but it hasn't done so *equivalently*.

Meanwhile, looking at this (again made-up) data:

![Made-up data in a single cluster above the no-effect line](../assets/research/claim2-equivalent.svg)

If you were told that robots took part and humans took part, you wouldn't be able to determine which ones were which. That is the difference between "reproduces" and "is equivalent to" (at least, in the Artie Project).

**TODO: Verify this statistical procedure**
To make this claim, we use an **equivalence test**: the two one-sided tests procedure (TOST; Schuirmann, 1987; Lakens, 2017).

For a primary outcome with human mean μ<sub>H</sub> and robot mean μ<sub>R</sub>, let *d* = μ<sub>R</sub> − μ<sub>H</sub>, and let Δ > 0 be the **equivalence margin**: the largest difference we would consider negligible, declared before the robot is run. Test two null hypotheses:

- H<sub>01</sub>: *d* ≤ −Δ (the robot is meaningfully lower)
- H<sub>02</sub>: *d* ≥ +Δ (the robot is meaningfully higher)

Each is tested with a one-sided Welch *t*-test (Welch, because the robot and human variances need not match). If **both** are rejected at level α, the robot is declared equivalent within ±Δ. This is the same as saying the 90% confidence interval for *d* (for α = 0.05) lies entirely inside (−Δ, +Δ). This is an attractive means for claiming equivalence because it is simple, intuitive, and only the published mean, standard deviation, and *n* for the human group are needed, so the test works with most published infant studies. Lakens, Scheel, and Isager (2018) is a practical tutorial, including how to plan the number of individuals.

Every equivalence test ends in one of three results, and all three should be reported:

| Result | Meaning | What to do |
|---|---|---|
| **Equivalent** | Both one-sided tests reject the null: the difference is shown to be smaller than Δ | Claim 2 holds for this outcome |
| **Different** | The confidence interval lies entirely outside ±Δ: the difference is shown to be larger than Δ | The mechanism fails this outcome |
| **Inconclusive** | Anything else, including "no significant difference" with a wide interval, and a significant difference whose interval still overlaps ±Δ | More individuals are needed. |

There's a little nuance here: a difference can be both significant and negligible. That is, the interval excludes zero but lies inside ±Δ. When that happens, there is evidence that the robot population is not *identical* to the human population, but the difference is too small to matter, so it still counts as equivalent. This is common with large samples, where even tiny differences (introduced by random sampling or by true differences leaking into this effect in ways that are negligable) become significant. It is one reason Δ exists. The other is that no test can show a difference is exactly zero, so "equivalent" has to mean "within a declared tolerance", and Δ is that tolerance.

Wording a result that achieves statistical equivalence looks like this:

> Under protocol *X* (benchmark version *v*), mechanism *M* (implementing theory *T-…*) is
> admissible, and is statistically equivalent to *\<population\>* on *\<outcomes\>* of
> *\<findings F-…\>* within margins *Δ* (two one-sided tests, α = 0.05, *n* robot individuals,
> *n* human subjects), at the *\<levels\>* level.

For example, with invented numbers:

> Under protocol P1-BP1 (benchmark v1), the NGST sucking controller (implementing theory T-M3) is
> admissible, and is statistically equivalent to preterm infants on suck rate and sucks per
> swallow during bottle feeding (F-M2), within ±0.15 Hz and ±0.5 sucks per swallow (two one-sided
> tests, α = 0.05, 20 robot individuals, 24 infants), at the behavioral and physiological levels.

Name every outcome tested, not only the ones that passed. If the claim is about *some* of them,
say which, and that the Holm correction was used (see
[Many outcomes and many experiments](#many-outcomes-and-many-experiments)). With only a few robot
individuals, the weaker claim is worded "within the human range", never "equivalent" (see
[When there are only a few robot individuals](#when-there-are-only-a-few-robot-individuals)).

#### Choosing the margin Δ

Δ makes or breaks Claim 2. If you choose one that is too wide, anything is equivalent. On the other hand, if you choose one that is too narrow, nothing is. Hence, there is some guidance on how to choose it, and it should be chosen *before* any robot experimental data exists.

Choose it from the first available item from this list:

1. **Between-study variation in the human effect.** If the finding has been replicated, the spread of the effect across studies (for example, τ from a meta-analysis) is how much humans themselves differ from study to study. A mechanism that lands within that spread is as close to the infants as a new infant study would be expected to be.
2. **The "small telescopes" margin** (Simonsohn, 2015): the effect size the original study had 33% power to detect. A difference smaller than this could not have been detected reliably by the study that produced the finding.
3. **A justified smallest effect of interest**, argued from the domain. For example, a difference in suck rate too small to matter for feeding.

Margins can be in raw units, if the robot's measure and the infants' measure have the same units, or standardized (as a fraction of the human standard deviation) if they don't. The choice should be declared along with Δ.

#### Primary outcomes and measurement mappings

The primary outcome is the statistic the human study reports, computed the same way, with the same exclusion rules. When the robot's sensor is not the instrument the human study used (a pressure transducer in the robot's mouth against one in a bottle nipple, say), the protocol declares a **measurement mapping** from the robot's data to the human measure. A mapping that requires parameters to be fitted to the human data counts as a free parameter.

Equivalence of means is the default. Where individual differences are part of the *finding*, the protocol can add an equivalence test on spread (for example, on the log ratio of standard deviations).

#### When there are only a few robot individuals

TODO: Verify this

With one or two robot individuals, TOST has almost no statistical power. The fallback is to treat each robot individual as a single case and compare it with the human sample using the Crawford–Howell test (Crawford & Howell, 1998). That test asks whether the case is abnormal relative to a small control sample. Report the estimated percentile of the robot among the infants, with its interval (Crawford & Garthwaite, 2002).

This supports a weaker claim, **within the human range**, and it must be worded that way. It is not equivalence. It is useful early in a project, and to decide whether it is worth running enough individuals for Claim 2.

#### Developmental trajectories

TODO: Think about this a bit

Many findings are about change over time: F-M2's coordination *maturing* over sessions, for example. For these, the *primary outcomes* are the parameters of the trajectory (e.g., its starting level, its rate of change, where it levels off), estimated per individual or with a mixed-effects model, and each parameter gets its own equivalence test.

A **mixed-effects model** fits every individual's trajectory at once. Each trajectory is described as the *population* trajectory (the "fixed effects": for example, an average starting level and an average rate of change) plus that individual's own deviation from it (the "random effects", assumed to be drawn from a distribution whose spread is also estimated). It is the usual choice for repeated measurements of the same individuals, because it keeps measurements of one individual from being counted as independent (the pseudoreplication problem from [Individuals](./research-glossary.md#individuals)), and because individuals with few or noisy sessions borrow strength from the rest instead of each being fitted alone. The fixed effects are then compared with the human study's, and the spread of the random effects tells you how much individuals differ, which can be compared too. Fitting each individual separately and then comparing the per-individual parameters is simpler, and is fine when every individual has plenty of sessions. This needs a **time mapping** from robot time (sessions, hours of experience) to infant age, declared in the protocol. A time mapping fitted to the human trajectory is a *free parameter*, and it is a powerful one, so it should be fitted on calibration experiments only.

#### Many outcomes and many experiments

TODO: Verify and think about this

A claim that a mechanism is equivalent on *all* of a set of outcomes is an intersection–union test (Berger, 1982). It holds only if every individual test passes at α, and **no multiplicity correction is needed**. The claim is already conservative, because every test has to pass.

A claim that a mechanism is equivalent on *some* of the outcomes (for example, reporting which of ten outcomes passed) does need a correction. Use Holm's procedure across the outcomes reported.

The difference is in how many chances there are to be wrong. A claim of "equivalent on *all* ten" is a single claim, and it can only be wrong if every one of the ten tests is wrong in its favor, so testing each at α keeps the chance of a false claim at or below α. A claim of "equivalent on outcomes 2, 5 and 7" is ten separate claims, one per outcome, and each has its own α chance of a false pass. With ten outcomes at α = 0.05, the chance that at least one passes falsely is up to about 40% (1 − 0.95<sup>10</sup>). A multiplicity correction makes each test stricter, so that the chance of *any* false pass across the whole report stays at α.

**Holm's procedure** (Holm, 1979) is the standard correction for this, and is never worse than the simpler Bonferroni correction. For each outcome, take the larger of its two one-sided *p*-values (that is the TOST *p*-value). Sort the *m* outcomes from smallest *p* to largest. Compare the smallest with α/*m*, the next with α/(*m* − 1), and so on, and stop at the first one that fails: it and every outcome after it are not declared equivalent. For example, with three outcomes and α = 0.05, the thresholds are 0.0167, 0.025 and 0.05.

### Claim 3: Generalizes

> A *mechanism* **generalizes** when it reproduces findings that it was not explicitly designed to.

A mechanism designed to reproduce experiment X that turns out also to reproduce Y and Z is far more convincing than one fitted to X, Y, and Z. To make that a claim, the protocol splits the benchmark into:

- **Calibration experiments**, which *free parameters* may be tuned on, and
- **Test experiments**, which nothing may be tuned on, and which are run once, after the mechanism is frozen.

For a mechanism that is cheap to run (in simulation, usually), the split can be replaced with leave-one-experiment-out cross-validation: tune on all but one experiment, test on that one, and repeat for each. On the robot, where every run costs hardware time and wear, a single declared split is the default.

Wording a result that achieves generalizability looks like this:

> Under protocol *X* (benchmark version *v*), mechanism *M* (implementing theory *T-…*) is
> admissible, and is statistically equivalent to *\<population\>* on *\<outcomes\>* of
> *\<findings F-…\>* within margins *Δ* (two one-sided tests, α = 0.05, *n* robot individuals,
> *n* human subjects), at the *\<levels\>* level, on the held-out test experiments
> *\<E-…\>*. Its *k* free parameters were tuned on the calibration experiments *\<E-…\>* only.

For example, with invented numbers:

> Under protocol P1-BP1 (benchmark v1), the NGST sucking controller (implementing theory T-M3) is
> admissible, and is statistically equivalent to preterm infants on suck rate and sucks per
> swallow (F-M2), within ±0.15 Hz and ±0.5 sucks per swallow (two one-sided tests, α = 0.05,
> 20 robot individuals, 24 infants), at the behavioral and physiological levels, on the held-out
> test experiments E-M2-2 and E-M2-3. Its 3 free parameters were tuned on E-M2-1 only.

If cross-validation was used instead of a single split, say so in place of the last sentence:
"in leave-one-experiment-out cross-validation over E-M2-1 to E-M2-3".

### Claim 4: More Plausible Than

> A *mechanism* is **more biologically plausible than another** when it generalizes better.

When extending Artie to meet findings, we will often find more than one model works. For example, perhaps we find that two competing models both enable Artie00 to localize sound. Which do we prefer? The one that is more *biologically plausible*. While that sounds reasonable (after all, we are attempting to model biology), what exactly does it mean? Here we define the term, as used by the Artie Project.

One *mechanism* is **more biologically plausible than another** when it predicts the human data better on experiments that neither was tuned on (held-out experiments). The comparison gives a difference, an uncertainty, and a decision, like a *t*-test does.

Only mechanisms that pass the protocol's [Claim 0](#claim-0-admissible) (they break no hard biological constraint) are compared, and only on experiments run under the same frozen [protocol](./research-process.md#the-process) and benchmark version. Being more plausible than a competitor is not the same as being plausible: a mechanism also needs Claims 1 to 3 to call it a good explanation, rather than only a better one.

Wording a result that achieves better plausibility looks like this:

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

This is the full form of the claim, with every part explained in the
[research process](./research-process.md#the-claims). When the comparison is not decisive, it is
still reported, worded as such: "Compared with the DST sucking controller (T-M2), it scores
Δelpd = 1.3 (SE 1.8) on held-out experiments: no clear difference."

### The default: expected log predictive density

**TODO: Verify all the stats choices here**

For each test experiment *e*, the human study's primary outcome *y<sub>e</sub>* is scored under each mechanism's **predictive distribution**: the distribution of that statistic across many simulated replications of the human study, each with the same number of subjects, drawn from the mechanism's individuals. Its log density is

  elpd<sub>e</sub>(*M*) = log *p*(*y<sub>e</sub>* | *M*, calibration data)

estimated from the replications (for example, with a kernel density estimate). Doing it this way needs only the human study's published statistic. Using one statistic per experiment also gives every experiment equal weight, however many subjects it had. When individual subjects' data is available, the same idea applies at the subject level (Vehtari, Gelman, & Gabry, 2017).

The comparison is the sum of the per-experiment differences, with its standard error:

  δ<sub>e</sub> = elpd<sub>e</sub>(*A*) − elpd<sub>e</sub>(*B*),  Δelpd = Σ<sub>e</sub> δ<sub>e</sub>,
  SE = √(*E* · Var<sub>e</sub>(δ<sub>e</sub>))

where *E* is the number of test experiments. Δelpd / SE reads like a *z*-statistic: positive favors *A*. With few test experiments, the standard error is itself unreliable. A common rule of thumb in the cross-validation literature is to treat |Δelpd| < 4, or small *E*, as no clear difference. The result should be reported in every case.

Only compare using experiments that both mechanisms can run. If *A* produces an observable that *B* can't, that experiment should not be considered a loss for *B*. It shows up as a difference in **coverage**, which the [plausibility profile](./research-process.md#reporting-the-plausibility-profile) reports separately.

### A normalized score per experiment

Log densities are hard to compare across experiments, so each experiment should also get a score placed between two reference points:

- **Null:** a mechanism that reproduces nothing beyond the baseline, such as one in which the manipulation has no effect.
- **Ceiling:** how well humans predict humans: the predictive distribution for a new replication of the human study, from a meta-analysis where one exists, or else from the study's own sampling distribution (an optimistic ceiling).

  *s<sub>e</sub>*(*M*) = (elpd<sub>e</sub>(*M*) − elpd<sub>e</sub>(null)) / (elpd<sub>e</sub>(ceiling) − elpd<sub>e</sub>(null))

0 is no better than the null, and 1 is as good as another human study. Noise can push it slightly outside that range, though.

### Alternatives

- **Bayes factors** (Kass & Raftery, 1995): the ratio of the two mechanisms' marginal likelihoods, which penalizes fine-tuning automatically. For simulation-based mechanisms these must be estimated by simulation-based inference (Cranmer, Brehmer, & Louppe, 2020), and approximate Bayesian computation estimates of them can be badly wrong when the summary statistics are not sufficient (Robert et al., 2011). Use them where the likelihood can be computed or well approximated.
- **Random-effects model selection** (Stephan et al., 2009; Rigoux et al., 2014): when individual human subjects' data is available and different infants might be best described by different mechanisms, this estimates how common each mechanism is in the population, rather than assuming one mechanism fits everyone.

### Robustness to tuning

The method also asks how hard the mechanism had to be tuned. The [protocol](./research-process.md#the-process) declares a range (a prior) for every free parameter. The **robustness** of a result is the fraction of draws from that range for which Claim 1 (or Claim 2) still holds. A mechanism that reproduces a finding across most of its range explains it. One that reproduces it only in a narrow, hand-found region has been fitted to it. Robustness is reported with the number of free parameters, and Bayes factors build the same penalty in.

## References

Entries are in [references.bib](./references.bib).

- Cranmer, K., Brehmer, J., & Louppe, G. (2020). The frontier of simulation-based inference. *PNAS*. DOI [10.1073/pnas.1912789117](https://doi.org/10.1073/pnas.1912789117) (`cranmer-frontier`)
- Gerstner, W., & Naud, R. (2009). How good are neuron models? *Science*. DOI [10.1126/science.1181936](https://doi.org/10.1126/science.1181936) (`gerstner-neuronmodels`)
- Izhikevich, E. M. (2004). Which model to use for cortical spiking neurons? *IEEE Transactions on Neural Networks*. DOI [10.1109/TNN.2004.832719](https://doi.org/10.1109/TNN.2004.832719) (`izhikevich-whichmodel`)
- Jolivet, R., et al. (2008). A benchmark test for a quantitative assessment of simple neuron models. *Journal of Neuroscience Methods*. DOI [10.1016/j.jneumeth.2007.11.006](https://doi.org/10.1016/j.jneumeth.2007.11.006) (`jolivet-benchmark`)
- Kass, R. E., & Raftery, A. E. (1995). Bayes factors. *Journal of the American Statistical Association*. DOI [10.1080/01621459.1995.10476572](https://doi.org/10.1080/01621459.1995.10476572) (`kass-bayesfactors`)
- Rigoux, L., et al. (2014). Bayesian model selection for group studies - revisited. *NeuroImage*. DOI [10.1016/j.neuroimage.2013.08.065](https://doi.org/10.1016/j.neuroimage.2013.08.065) (`rigoux-bms`)
- Robert, C. P., et al. (2011). Lack of confidence in approximate Bayesian computation model choice. *PNAS*. DOI [10.1073/pnas.1102900108](https://doi.org/10.1073/pnas.1102900108) (`robert-abc`)
- Stephan, K. E., et al. (2009). Bayesian model selection for group studies. *NeuroImage*. DOI [10.1016/j.neuroimage.2009.03.025](https://doi.org/10.1016/j.neuroimage.2009.03.025) (`stephan-bms`)
- Teeter, C., et al. (2018). Generalized leaky integrate-and-fire models classify multiple neuron types. *Nature Communications*. DOI [10.1038/s41467-017-02717-4](https://doi.org/10.1038/s41467-017-02717-4) (`teeter-glif`)
- Vehtari, A., Gelman, A., & Gabry, J. (2017). Practical Bayesian model evaluation using leave-one-out cross-validation and WAIC. *Statistics and Computing*. DOI [10.1007/s11222-016-9696-4](https://doi.org/10.1007/s11222-016-9696-4) (`vehtari-loo`)

[Back to Research Glossary](./research-glossary.md) | [Forward to Research Projects](./projects/README.md) | [Research plan](./README.md)
