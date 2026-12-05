# Biological Plausibility

[Back to Research Protocol](./research-protocol.md) | [Forward to Research Projects](./projects/README.md) | [Research plan](./README.md)

**Status: Draft.** This is how Artie compares one mechanism with another: the plausibility score.
It builds on the [research protocol](./research-protocol.md), which decides whether a mechanism
reproduces the infants' data at all. Comments welcome.

## Summary

When extending Artie to meet findings, we will often find more than one model works. For example,
perhaps we find that two competing models both enable Artie00 to localize sound. Which do we prefer?
The one that is more *biologically plausible*. While that sounds reasonable (after all, we are
attempting to model biology), what exactly does it mean? This document describes how we
operationalize the term.

One mechanism is *more* plausible than another when it predicts the human data better on
experiments that neither was tuned on (held-out experiments). The comparison gives a difference, an
uncertainty, and a decision, like a *t*-test does:

> Compared with the DST sucking controller (T-M2), the NGST sucking controller (T-M3) scores
> Δelpd = 6.2 (SE 2.1) on the held-out experiments of newborn-feeding v1.

That sentence is the last part of the claim a project reports under the
[research protocol](./research-protocol.md#summary), which also explains each part of it.

Only mechanisms that pass the protocol's [Claim 0](./research-protocol.md#claim-0-admissible)
(they break no hard biological constraint) are compared, and only on experiments run under the same
frozen [protocol](./research-protocol.md#the-protocol) and benchmark version. Being more plausible
than a competitor is not the same as being plausible: a mechanism also needs Claims 1 to 3 to call
it a good explanation, rather than only a better one.

## Claim 4: More plausible than

Comparing two mechanisms *A* and *B* is where the method behaves most like an ANOVA or a
*t*-test: it gives a difference, an uncertainty, and a decision. Equivalence tests alone can't do
this, since two mechanisms may both pass, both fail, or pass different experiments.

### The default: expected log predictive density

For each test experiment *e*, the human study's primary outcome *y<sub>e</sub>* is scored under each
mechanism's **predictive distribution**: the distribution of that statistic across many simulated
replications of the human study, each with the same number of subjects, drawn from the
mechanism's individuals. Its log density is

  elpd<sub>e</sub>(*M*) = log *p*(*y<sub>e</sub>* | *M*, calibration data)

estimated from the replications (for example, with a kernel density estimate). Doing it this way
needs only the human study's published statistic. Using one statistic per experiment also gives every
experiment equal weight, however many subjects it had. When individual subjects' data is
available, the same idea applies at the subject level (Vehtari, Gelman, & Gabry, 2017).

The comparison is the sum of the per-experiment differences, with its standard error:

  δ<sub>e</sub> = elpd<sub>e</sub>(*A*) − elpd<sub>e</sub>(*B*),  Δelpd = Σ<sub>e</sub> δ<sub>e</sub>,
  SE = √(*E* · Var<sub>e</sub>(δ<sub>e</sub>))

where *E* is the number of test experiments. Δelpd / SE reads like a *z*-statistic: positive
favors *A*. With few test experiments, the standard error is itself unreliable. A common rule of
thumb in the cross-validation literature is to treat |Δelpd| < 4, or small *E*, as no clear
difference. The result is reported in every case.

Only experiments that both mechanisms can run enter the comparison. If *A* produces an observable
that *B* can't, that experiment is not a loss for *B*. It shows up as a difference in **coverage**, which
the [plausibility profile](./research-protocol.md#reporting-the-plausibility-profile) reports separately.

### A normalized score per experiment

Log densities are hard to compare across experiments, so each experiment also gets a score
placed between two reference points:

- **Null:** a mechanism that reproduces nothing beyond the baseline, such as one in which the
  manipulation has no effect.
- **Ceiling:** how well humans predict humans: the predictive distribution for a new replication of
  the human study, from a meta-analysis where one exists, or else from the study's own sampling
  distribution (an optimistic ceiling).

  *s<sub>e</sub>*(*M*) = (elpd<sub>e</sub>(*M*) − elpd<sub>e</sub>(null)) / (elpd<sub>e</sub>(ceiling) − elpd<sub>e</sub>(null))

0 is no better than the null, and 1 is as good as another human study. Noise can push it slightly
outside that range. This is the closest the method comes to a 0–1 plausibility score, and it only means
something for a named experiment in a named benchmark version.

### Alternatives

- **Bayes factors** (Kass & Raftery, 1995): the ratio of the two mechanisms' marginal likelihoods,
  which penalizes fine-tuning automatically. For simulation-based mechanisms these must be
  estimated by simulation-based inference (Cranmer, Brehmer, & Louppe, 2020), and approximate
  Bayesian computation estimates of them can be badly wrong when the summary statistics are not
  sufficient (Robert et al., 2011). Use them where the likelihood can be computed or well
  approximated.
- **Random-effects model selection** (Stephan et al., 2009; Rigoux et al., 2014): when individual
  human subjects' data is available and different infants might be best described by different
  mechanisms, this estimates how common each mechanism is in the population, rather than assuming
  one mechanism fits everyone.

### Robustness to tuning

The method also asks how hard the mechanism had to be tuned. The [protocol](./research-protocol.md#the-protocol) declares a range (a prior)
for every free parameter. The **robustness** of a result is the fraction of draws from that range
for which Claim 1 (or Claim 2) still holds. A mechanism that reproduces a finding across most of
its range explains it. One that reproduces it only in a narrow, hand-found region has been fitted to it.
Robustness is reported with the number of free parameters, and Bayes factors build the same
penalty in.

## The same method applied to models of neurons

The same steps apply when comparing, say, spiking neuron models, where the data sits at levels
C and N rather than B and P:

- Experiments are recordings: spike-time prediction against held-out recordings (scored, for
  instance, by the coincidence factor Γ; Jolivet et al., 2008), firing-rate and interspike-interval
  distributions, and population correlations.
- [Claim 0](./research-protocol.md#claim-0-admissible) includes the firing behaviors a model cannot produce at all (Izhikevich, 2004).
- Claim 4 is the question "does a more complicated model buy anything?". Gerstner and Naud (2009)
  and Teeter et al. (2018) asked exactly this, and the answer depends on the data the models are
  compared against. That is the point of crediting plausibility at [verified levels](./research-protocol.md#observables-and-levels) only.

## What the score does not do

- **It does not give an absolute plausibility.** Every result is relative to a benchmark
  version, and adding experiments can change it. There is no fixed denominator of "all possible
  experiments", so there is no "100% coverage".
- **It does not compare mechanisms on experiments one of them cannot run.** Those show up as
  differences in coverage, reported in the
  [plausibility profile](./research-protocol.md#reporting-the-plausibility-profile), not as a score.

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
