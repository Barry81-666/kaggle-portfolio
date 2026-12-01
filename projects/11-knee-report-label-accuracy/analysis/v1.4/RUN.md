# Reproducing the definition-alignment and majority-vote analyses

The exploratory v1.4 plan was finalized locally before execution and published in full afterward. [Publication record](FREEZE_DEVIATION.md)

Start in `projects/11-knee-report-label-accuracy/analysis/v1.4`. Use R 4.5.1 and the parent `renv.lock`. The analysis uses data.table and jsonlite. Figures also use ggplot2.

Set `RSNA_PUBLIC_DATA` to the existing external directory holding the five approved, versioned public label files listed in `../../results/source_files.csv`. Set `RSNA_V14_WORK` to a different directory outside the checkout for bootstrap and simulation replicate arrays. Do not put raw labels, reports or study identifiers in this repository.

```sh
Rscript test-core.R
Rscript 01_alignment.R
Rscript 02_simulation.R
Rscript 03_figures.R
python3 04_review.py
```

The execution manifest verifies the v1.4 plan files. The alignment entry point checks the five source-file hashes and schema, aligns the 4,349 study IDs in memory, and reconstructs the previous agreement estimates and complete binary-pattern counts. The simulation uses those aggregate pattern counts. [Seed and implementation details](IMPLEMENTATION.md)

## Aggregate outputs in `../../results/v1.4`

- `alignment-eligibility.csv`: count screen for both targets; all 24 rows exclude a new LCM.
- `alignment-denominators.csv`, `yunus-code-counts.csv`: known/positive/excluded counts and all observed numeric-code counts, including undocumented codes retained as missing.
- `alignment-paired-changes.csv`: Pilkwang/Yunus agreement, kappa, discordance and both positive fractions before/after on fixed paired samples; 2,000 joint cohort bootstrap draws, percentile intervals and valid denominators.
- `alignment-moderate-single-source.csv` records the before/after positive fraction for Yunus.
- `nonharmonized-five-source-context.csv` gives before/after pairwise comparisons with the documented mapping applied to Pilkwang and Yunus.
- `simulation-pattern-calibration.csv`, `simulation-cohort.csv`: original five-complete patterns, selected population, positive fractions, filter retention and abstention reasons.
- `simulation-dgm.csv`: each scenario's assumptions, seed, retained sample summary, truth prevalence and timing. The prevalence proxy and truth parameters specify the scenario.
- `simulation-summary.csv`: full and retained-sample results. Suffixes `_estimate`, `_mcse`, `_valid` give conditional-on-valid means/proportions, Monte Carlo SEs and valid replicate counts. Selection probabilities also have all-attempt denominators; reference/truth failures and oracle non-tied denominators are explicit. Equal true AUC leaves global misselection blank. Tied reference rankings are reported separately and do not count as selecting either model.
- `simulation-paired-contrasts.csv`: retained-minus-full differences on jointly valid replicates; these combine sample selection and sample-size changes. The three `common_subset_*` contrasts are zero because reference labels coincide on that subset, as asserted on all 32 patterns and every draw.
- `software-checks.csv` and the run JSON files record software tests, plan/source hash checks, reconstruction of earlier results, and replicate counts.

`label_bias` compares reference AUC with synthetic-truth AUC on identical evaluated cases. `selection_effect` compares that subset's synthetic-truth AUC with specified full-population AUC; `total_bias = label_bias + selection_effect` is checked in every replicate. For unequal AUCs, `misselection_global` uses the full-population target ordering. `oracle_disagreement` compares non-tied reference and truth orderings on the same realized sample; it is a distinct finite-sample endpoint and can differ from global misselection. Monte Carlo SE describes simulation precision conditional on the scenario assumptions.

The [analysis supplement](REVIEW.md) contains the detailed findings, figures and source definitions; the completed [project report](../../report.md) presents their interpretation.

The [release validation record](../../results/v1.4/validation.json) includes the original comparison with the pre-v1.4 tree. Repeating that comparison with `05_validate.py` requires retained copies of both the pre-extension baseline and the v1.4 release snapshot. The [execution manifest](freeze-manifest.json) records the original execution hashes and the hashes of later document editions.
