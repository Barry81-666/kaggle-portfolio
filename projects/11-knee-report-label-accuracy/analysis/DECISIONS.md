# Research decisions and amendments

| Date | Version | Design |
| --- | --- | --- |
| 2026-10-28 | v1.0 | Defined a public-data study after looking at published summaries and file schemas. |
| 2026-10-28 | v1.1 | Specified the primary cohorts, estimands and model assumptions before running the empirical analyses. |
| 2026-10-28 | v1.2 | Focused on label agreement, the latent report-state model and AUC misclassification before examining their outcomes. |
| 2026-10-29 | v1.3 | Added source clustering and an interval-method comparison after examining the v1.2 results. |
| 2026-10-29 | v1.4 | Added exploratory definition alignment and a majority-reference simulation. |

An earlier October 28 proposal considered a held-out expert-label comparison. The study moved to public report labels before acquiring or analyzing expert labels.

## v1.1: design amendments

On October 28, 2026, v1.1 revised the initial v1.0 design in four ways:

1. Use all selected final submissions as the primary score cohort and bootstrap whole teams. Use private-best selection for sensitivity analysis.
2. Stratify the variance benchmark using the sample-size-weighted mean score M. Use private-score strata for sensitivity analysis.
3. Interpret latent model parameters against a report-extraction target. Use explicit sensitivity/specificity grids for the misclassification simulation, with any latent-model inputs reserved for extraction-error scenarios.
4. Define the core scope as score agreement, a sampling reference, label agreement, and four baseline misclassification scenarios (rho=0/0.2, n=58/977). Treat the dependent latent model and joint stress grid as extensions.

At this point the inputs examined were public aggregate claims, schemas and synthetic software tests. The 16-scenario sampling reference subsequently used 2,000 synthetic replicates per scenario. The empirical leaderboard extraction was retired when the study scope narrowed.

## v1.2: label agreement and misclassification

The [v1.2 plan](SAP.md) specified source-specific abstention rules, including Yunus's 0.05 for unmentioned findings, a five-source complete-case estimand for the independent latent model, and a native-R Gibbs sampler with an orientation constraint. It also specified the baseline misclassification cases and interval design. Public source descriptions, schemas and the earlier synthetic reference had been inspected.

- The five versioned label tables cover the 4,349-study Dread intersection. The descriptive analysis used 2,000 joint study-bootstrap draws. Complete-case samples ranged from 573 to 3,987.
- The latent-model analysis covered 12 findings and three accuracy-prior settings with four chains per fit. For synovitis the primary and uniform-prior fits failed convergence checks after one extension. The other primary fits converged and showed substantial response-pattern misfit. The saved estimates serve as model diagnostics.
- Four baseline misclassification scenarios used 2,000 replicates per cell and 399 paired bootstrap resamples per interval. Bias Monte Carlo standard error was below 0.005 in each cell. The simulation inputs came from the specified parameter grid.
- The final summaries also include source labels and Monte Carlo standard errors for ranking outcomes derived from the saved draws.

## v1.3: post-hoc interpretation and interval sensitivity, 2026-10-29

These exploratory analyses followed inspection of the primary label and simulation results:

1. Cluster the five sources by average linkage with dissimilarity `1 - mean(Cohen kappa)`. Weight the 12 findings equally and use paired-known denominators. Compare median kappa and five-source-complete-case kappa as alternatives. The two-cluster cut followed inspection of the heatmap. Stability used 1,000 joint study-bootstrap samples, seed 2026102901. The clustering describes marginal label similarity.
2. Compare four 95% intervals on the same 4,000 independent synthetic samples with known labels: n=58, prevalence=0.15, binormal true AUC=0.90, seed 2026102902. Compare percentile bootstrap intervals with 399 and 1,999 resamples (399 as a nested prefix), DeLong normal intervals clipped to [0,1], and logit-delta intervals using DeLong variance. At least 80% of bootstrap resamples must be valid. DeLong requires at least two observations per class. Zero variance yields a degenerate normal interval and an undefined logit interval. Report failures, coverage among valid intervals, successful coverage across all attempts, width, MCSE and paired coverage differences relative to bootstrap-399.

All three clustering summaries and the 1,000 bootstrap samples produced the same two-group cut. Increasing bootstrap draws had little effect on coverage. The logit intervals improved coverage among valid intervals with more undefined cases.

## v1.4: definition alignment and consensus-reference selection, 2026-10-29

The [exploratory plan](v1.4/SAP-v1.4.md) was finalized locally before execution and published in full afterward. Publisher descriptions support an any-affirmed target for two sources and a moderate-or-greater target for one. The simulation uses group-inherited errors to compare five-source majority evaluation on all complete cases and on the subset where both groups agree. The two reference rules assign identical labels on the retained subset. See the [analysis supplement](v1.4/REVIEW.md).
