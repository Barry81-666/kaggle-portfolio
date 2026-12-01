# Aggregate results

The [report](../report.md) gives the methods and interpretation.

| Outputs | Content |
| --- | --- |
| [Source versions and hashes](source_files.csv) | Versions, URLs and hashes of the five primary sources |
| [Agreement summaries](T4_agreement.csv) | Positive/missing fractions, kappa/PABAK, Fleiss kappa and majority-disagreement summaries with joint-bootstrap intervals |
| [Source denominators](T4_denominators.csv), [paired denominators](T4_pair_denominators.csv) | Known, complete-case and comparable-study counts |
| [Threshold and missing-label sensitivities](T4_sensitivity.csv) | Descriptive estimates under alternate thresholds and unknown-label rules |
| [Source similarity groups](T5_clusters.csv), [memberships](T5_membership.csv), [focus findings](T5_focus.csv) | Exploratory similarity groups, bootstrap co-membership and paired denominators by finding |
| [Model eligibility](T6_eligibility.csv) | Complete-case count and model eligibility for each finding |
| [Latent-parameter summaries](T6_latent_parameters.csv) | Sampler quantiles, R-hat/ESS and boundary fractions for model diagnostics |
| [Predictive checks](T6_predictive_checks.csv), [pattern summaries](T6_pattern_checks.csv) | Model-fit checks on aggregated response patterns |
| [AUC simulation results](T7_simulation.csv) | Both model AUCs and paired-difference performance; MCSEs and failures |
| [Model ordering](T7_ordering.csv), [DGM checks](T7_dgm.csv) | Synthetic model ordering, ties and reversals, and realized generating parameters |
| [Interval-method comparison](T8_interval_sensitivity.csv), [sample diagnostics](T8_sample_diagnostics.csv) | Exploratory interval comparison on synthetic expert samples, with coverage, paired MCSEs, failures and widths |

`labels-run.json`, `latent-run.json` and `simulation-run.json` record the original execution settings. `clusters-run.json` and `intervals-run.json` record the exploratory settings.

Agreement intervals use the percentile bootstrap. Latent-model quantiles are provided for diagnostics because the primary model has poor predictive fit. In the correction simulations, interval coverage uses valid intervals as its denominator and failures are reported separately. The oracle correction treats the calibration parameters as known and retains out-of-range estimates.

Logit intervals in the exploratory comparison are undefined at boundary AUC or zero variance. All-attempt coverage counts these failures in the denominator. Valid-interval coverage is reported alongside it.
