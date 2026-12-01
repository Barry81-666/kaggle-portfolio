# Software and analysis checks

The original analyses ran on 2026-10-28 and the exploratory additions on 2026-10-29, using R 4.5.1 and the package versions pinned in `renv.lock`.

## Statistical software

- All R sources parse and the synthetic tests pass.
- Rank AUC agrees with pROC for tied scores and undefined single-class cases.
- Kappa handles missing pairs and degenerate margins. Majority votes exclude the source being compared and leave ties missing.
- Compressed response-pattern bootstrap statistics match expanded observations for paired agreement, Cohen kappa, PABAK and Fleiss kappa.
- The latent sampler's prior predictive probabilities normalize and the draws satisfy the orientation constraint. All simulated parameters recover within 0.00695 of truth under the correctly specified synthetic model (R-hat <1.01, bulk ESS >400).
- Weighted paired bootstrap AUCs match literal resampling with tied scores.
- The independent-error AUC identity passes a paired generating-mechanism check (error −0.000205 in 300,000 synthetic observations) and the 100-replicate test (mean error 0.000351, MCSE 0.000593). The identity fails under the score-dependent counterexample.
- The correction retains out-of-range estimates and rejects near-zero scale factors. A common positive scale factor preserves the model ordering in every simulation run.

## Original analyses

- The agreement analysis compares five sources across 12 findings for a 4,349-study intersection. Intervals use 2,000 joint bootstrap resamples. Sensitivities vary thresholds and treatment of unknown labels.
- The latent-class analysis uses 36 four-chain fits, with one chain-length extension allowed per fit. Eleven of 12 primary fits pass the chain diagnostics. Synovitis fails, and the 11 converged fits show severe response-pattern misfit.
- All four AUC correction scenarios completed 2,000 replicates and 399 paired bootstrap draws per interval. Bias MCSE is below 0.005 for all four scenarios. Output tables include failures, out-of-range corrections and Monte Carlo uncertainty.
- knitr renders the report tables from the aggregate CSVs in `results/`.

## Exploratory analyses

- Clustering with mean-kappa average linkage recovers the same partition under the median-kappa and five-source-complete-case sensitivities. All 1,000 joint study resamples retain it.
- All four interval methods use the same 4,000 synthetic samples, with the first 399 draws nested within the 1,999-draw bootstrap. DeLong AUC, variance and normal intervals match pROC, including tied scores. Boundary AUC triggers the expected pROC warning and leaves the logit interval undefined.
- Interval outputs give failures, conditional and all-attempt coverage, paired difference MCSEs and interval widths.
- [v1.4 checks](v1.4/RUN.md) cover definition alignment and the consensus-selection simulations.

## Source files

The five primary inputs passed study-ID uniqueness, column allowlist and score-range checks. [Source versions and file hashes](../results/source_files.csv) identify the inputs. Four publishers' metadata APIs returned the pinned versions and licenses at the original release. Dread v3 is documented in the earlier metadata audit. [Public label sources](SOURCE_AUDIT.md).
