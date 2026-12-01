---
title: "Knee Diagnostic Labels Without a Gold Standard"
subtitle: "Definition alignment, consensus-reference selection and shared label errors"
format: gfm
---



## What I found

1. **Definition differences account for most of the observed disagreement between Pilkwang and Yunus.** Yunus's mild code 0.25 had been counted negative under the original 0.5 threshold. Aligning the two sources on identical paired cases raises effusion agreement from 60.2% to 99.5% (κ 0.31 to 0.99) and synovitis agreement from 68.4% to 98.7%. The sources were in different groups under the original coding.
2. **Majority-vote references can favour models sharing the majority's labelling style.** At equal true AUC, the primary simulation favours the model that shares the Steven/Pilkwang/Lixin labelling style in 10 of 12 findings. The other model is favoured for both meniscus findings. With no inherited style, selection is near 50%. Swapping the inherited styles reverses the direction. Filtering on group agreement changes both the cases evaluated and the true model ordering.
3. **AUC correction breaks down when label errors depend on model scores.** In the original score-dependent simulation at n=977, the correction with known error parameters has bias +0.1274 and nominal 95% interval coverage of 12.4%. The same correction removes most bias when label errors are independent of scores conditional on the true class.

## Design and provenance

The original [analysis plan](analysis/SAP.md) was finalized before the primary agreement, latent-model and correction results were available. Clustering, the interval comparison and v1.4 were exploratory additions. The [research decisions](analysis/DECISIONS.md) record their sequence.

The cohort comprises 4,349 study identifiers shared by five public CC0 extraction files from Dread v3, Steven v6's original full/v1 release, Pilkwang v1, Yunus v3 and Lixin v1. See the [public label sources](analysis/SOURCE_AUDIT.md) and [file hashes](results/source_files.csv).

## Exploratory v1.4 definition alignment and majority voting

In Pilkwang's verdicts, YES, NO and UNK map to positive, negative and missing. In Yunus's scores, 0.25, 0.55 and 0.90–1 count as positive and 0 as negative. Unmentioned, uncertain and three undocumented scores are coded as missing. The resulting label captures any affirmed finding in the report, including mild findings.

Pilkwang and Yunus document definitions that can be aligned. Yunus also documents a moderate-or-greater category, for which the positive fraction matches the original coding on the same known cases. Steven, Dread and Lixin retain their original codes in the five-source summaries. See the [complete mapping](analysis/v1.4/DEFINITION_MAPPING.md), [120-row specification](analysis/v1.4/definition-map.csv), [source documentation](analysis/v1.4/source-documents.csv) and [run guide](analysis/v1.4/RUN.md).

### Documented alignment on identical paired samples

| Finding | Same paired n | Before | After | Change, pp (95% bootstrap interval) | Kappa before → after |
| --- | --- | --- | --- | --- | --- |
| ACL | 3887 | 91.1% | 99.2% | +8.1 (+7.3, +9.0) | 0.756 → 0.980 |
| MCL | 3890 | 88.0% | 99.4% | +11.4 (+10.3, +12.4) | 0.481 → 0.979 |
| Medial Meniscus | 3990 | 90.0% | 97.0% | +7.0 (+5.9, +8.0) | 0.802 → 0.939 |
| Lateral Meniscus | 3817 | 91.7% | 98.0% | +6.3 (+5.4, +7.3) | 0.765 → 0.950 |
| Medial OA | 3035 | 81.5% | 98.4% | +16.8 (+15.4, +18.3) | 0.635 → 0.967 |
| Lateral OA | 2690 | 82.1% | 97.6% | +15.5 (+14.0, +17.0) | 0.593 → 0.950 |
| PF OA | 3356 | 80.1% | 98.3% | +18.1 (+16.7, +19.6) | 0.617 → 0.964 |
| Effusion | 3858 | 60.2% | 99.5% | +39.4 (+37.8, +40.9) | 0.311 → 0.989 |
| Synovitis | 599 | 68.4% | 98.7% | +30.2 (+26.4, +34.0) | 0.252 → 0.916 |
| Baker's | 2195 | 80.9% | 98.8% | +17.9 (+16.3, +19.6) | 0.617 → 0.976 |
| Contusion | 2633 | 76.7% | 91.0% | +14.2 (+12.3, +16.1) | 0.506 → 0.820 |
| Fracture | 1485 | 98.0% | 99.4% | +1.3 (+0.8, +2.0) | 0.928 → 0.978 |

Intervals use 2,000 valid joint study-bootstrap draws. The principal change is that Yunus's mild score of 0.25 becomes positive under the same report target as Pilkwang's verdict. Effusion disagreement falls from 39.8% to 0.5% and synovitis disagreement from 31.6% to 1.3%. Contusion retains the largest residual disagreement, about 9%.

![Paired definition alignment](figures/v1.4/definition-alignment.png)

Full positive-fraction changes and known/excluded counts are in [paired changes](results/v1.4/alignment-paired-changes.csv) and [denominators](results/v1.4/alignment-denominators.csv). [Five-source context](results/v1.4/nonharmonized-five-source-context.csv) remains explicitly non-harmonized.

### Simulation design and all 13 scenarios

G1 comprises Steven, Pilkwang and Lixin. G2 comprises Dread and Yunus. A inherits G1 style and B inherits G2 style except in the swap control. The simulation preserves each finding's original five-source-complete **joint label-pattern distribution** in expectation. The generating model sets hypothetical truth, inherited score errors and each model's full-population true AUC.

The three main scenarios use A/B true AUCs of **0.85/0.85**, **0.86/0.85** and **0.85/0.86**, with inheritance variance 0.5, equal group weight in the truth mechanism, truth slope 4 and prevalence multiplier 1. Each has 2,000 replicates per finding. Ten sensitivity scenarios (1,000 replicates each) vary inheritance, swap the inherited group or vary the assumed truth mechanism and prevalence. See the [13 scenarios](analysis/v1.4/SIMULATION_SCENARIOS.md) and [generator](analysis/v1.4/SAP-v1.4.md#5-empirically-constrained-simulation-generator).

The simulations use the original complete-label subset for each finding (573–3,987 studies), with the original coding and a prevalence anchor set by the scenario.

| Scenario | AUC A | AUC B | Inheritance variance | A inherits | Truth weight G1 | Truth slope | Prevalence multiplier | Replicates |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| equal_true_auc | 0.85 | 0.85 | 0.5 | G1 | 0.5 | 4 | 1 | 2000 |
| A_better | 0.86 | 0.85 | 0.5 | G1 | 0.5 | 4 | 1 | 2000 |
| B_better | 0.85 | 0.86 | 0.5 | G1 | 0.5 | 4 | 1 | 2000 |
| no_inheritance | 0.85 | 0.85 | 0 | G1 | 0.5 | 4 | 1 | 1000 |
| weak_inheritance | 0.85 | 0.85 | 0.25 | G1 | 0.5 | 4 | 1 | 1000 |
| strong_inheritance | 0.85 | 0.85 | 0.75 | G1 | 0.5 | 4 | 1 | 1000 |
| swap_training_groups | 0.85 | 0.85 | 0.5 | G2 | 0.5 | 4 | 1 | 1000 |
| truth_favors_group1 | 0.85 | 0.85 | 0.5 | G1 | 0.75 | 4 | 1 | 1000 |
| truth_favors_group2 | 0.85 | 0.85 | 0.5 | G1 | 0.25 | 4 | 1 | 1000 |
| weak_truth_alignment | 0.85 | 0.85 | 0.5 | G1 | 0.5 | 2 | 1 | 1000 |
| strong_truth_alignment | 0.85 | 0.85 | 0.5 | G1 | 0.5 | 8 | 1 | 1000 |
| lower_prevalence | 0.85 | 0.85 | 0.5 | G1 | 0.5 | 4 | 0.5 | 1000 |
| higher_prevalence | 0.85 | 0.85 | 0.5 | G1 | 0.5 | 4 | 1.5 | 1000 |

### Direct-majority mechanism controls

![Direct-majority controls across all twelve findings](figures/v1.4/majority-style-controls.png)

The no-inheritance control spans P(A)=47.1%–51.7%. The primary inherited-style scenario favours A in ten findings, with medial and lateral meniscus favouring B (P(A)=28.75% and 36.15%). Swapping the inherited groups reverses these directions, including the two meniscus findings. The assumed inheritance variance is 0 for the no-inheritance control and 0.5 for the other two scenarios.

### Equal underlying quality: full and retained results

Both full-population true AUCs are 0.85. P(A) is the proportion of simulations that select A. Reference ΔAUC is A minus B against the reference, and truth ΔAUC is the same difference against simulated truth on the evaluated cases. The table gives observed retained counts. [Simulation counts and MCSEs](results/v1.4/simulation-dgm.csv).

| Finding | Complete n | Observed retained n (%) | P(A), full | P(A), retained | Ref ΔAUC, full | Ref ΔAUC, retained | Truth ΔAUC, retained |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ACL | 3873 | 3482 (89.9%) | 100.0% | 2.1% | +0.043 | -0.015 | -0.010 |
| MCL | 3863 | 3375 (87.4%) | 100.0% | 0.8% | +0.170 | -0.026 | -0.021 |
| Medial Meniscus | 3987 | 3388 (85.0%) | 28.7% | 75.8% | -0.003 | +0.004 | +0.002 |
| Lateral Meniscus | 3808 | 3348 (87.9%) | 36.1% | 45.6% | -0.003 | -0.001 | -0.001 |
| Medial OA | 3020 | 2377 (78.7%) | 100.0% | 1.2% | +0.077 | -0.015 | -0.013 |
| Lateral OA | 2665 | 2107 (79.1%) | 100.0% | 0.3% | +0.101 | -0.021 | -0.018 |
| PF OA | 3329 | 2603 (78.2%) | 100.0% | 1.6% | +0.070 | -0.015 | -0.012 |
| Effusion | 3856 | 2262 (58.7%) | 100.0% | 8.4% | +0.149 | -0.009 | -0.008 |
| Synovitis | 573 | 354 (61.8%) | 100.0% | 58.5% | +0.097 | +0.005 | +0.018 |
| Baker's | 2164 | 1602 (74.0%) | 100.0% | 0.2% | +0.101 | -0.023 | -0.020 |
| Contusion | 2453 | 1786 (72.8%) | 100.0% | 0.6% | +0.059 | -0.020 | -0.014 |
| Fracture | 1306 | 1199 (91.8%) | 95.0% | 3.6% | +0.024 | -0.026 | -0.016 |

In the equal-AUC effusion scenario, direct majority selects A in all 2,000 replicates and group-agreement filtering selects A in 8.4% of replicates.

Filtering retains 58.7%–91.8% of the complete-label subset, hence abstains on 8.2%–41.3%. For effusion it retains 2,262 of 3,856 complete cases; for synovitis 354 of 573, only 8.1% of the original 4,349 studies. G2 ties and between-group disagreement are reported separately in [cohort calibration](results/v1.4/simulation-cohort.csv).

![Equal true AUC selection](figures/v1.4/equal-auc-selection.png)

On the common retained cases, direct-majority and group-agreement reference labels are identical, so their AUCs and selected models coincide.

### AUC distortion and filtering's selection effect

The following is mean(reference AUC − synthetic-truth AUC) on identical evaluated cases, in the equal-true-AUC scenario. It isolates label-reference distortion from population selection. Exact MCSEs and valid denominators are in [the complete summary](results/v1.4/simulation-summary.csv).

| Finding | Full bias A | Full bias B | Retained bias A | Retained bias B |
| --- | --- | --- | --- | --- |
| ACL | +0.060 | +0.017 | +0.065 | +0.069 |
| MCL | +0.051 | -0.119 | +0.079 | +0.085 |
| Medial Meniscus | +0.052 | +0.055 | +0.055 | +0.053 |
| Lateral Meniscus | +0.058 | +0.061 | +0.068 | +0.067 |
| Medial OA | +0.054 | -0.023 | +0.042 | +0.044 |
| Lateral OA | +0.050 | -0.051 | +0.048 | +0.051 |
| PF OA | +0.057 | -0.013 | +0.040 | +0.043 |
| Effusion | +0.050 | -0.099 | +0.030 | +0.031 |
| Synovitis | +0.085 | -0.012 | +0.051 | +0.064 |
| Baker's | +0.050 | -0.051 | +0.042 | +0.045 |
| Contusion | +0.043 | -0.015 | +0.056 | +0.062 |
| Fracture | +0.061 | +0.036 | +0.068 | +0.079 |

For effusion, full-sample reference AUC bias is about +0.050 for A and −0.099 for B. Filtering reduces the difference in bias, leaving about +0.030 and +0.031, respectively. It also changes the true AUCs in the retained subset. The outputs give `selection_effect = truth AUC on evaluated cases − full-population target` and `total_bias = label_bias + selection_effect`.

![AUC label-reference bias](figures/v1.4/auc-label-bias.png)

### Unequal true AUC: model selection

Error here means choosing the lower **full-population** true-AUC model. The retained subset can have a different true ordering, so this is distinct from disagreement with the synthetic-truth ranking on the same realized test sample. Both endpoints, ties, failures and paired contrasts are supplied.

| Finding | A better: full error | A better: retained error | B better: full error | B better: retained error |
| --- | --- | --- | --- | --- |
| ACL | 0.0% | 93.5% | 100.0% | 0.5% |
| MCL | 0.0% | 99.0% | 100.0% | 0.3% |
| Medial Meniscus | 41.5% | 8.1% | 10.8% | 49.4% |
| Lateral Meniscus | 46.0% | 35.1% | 21.3% | 27.8% |
| Medial OA | 0.0% | 94.8% | 100.0% | 0.3% |
| Lateral OA | 0.0% | 98.4% | 100.0% | 0.1% |
| PF OA | 0.0% | 94.0% | 100.0% | 0.3% |
| Effusion | 0.0% | 80.5% | 100.0% | 3.8% |
| Synovitis | 0.0% | 34.4% | 100.0% | 55.1% |
| Baker's | 0.0% | 98.9% | 100.0% | 0.2% |
| Contusion | 0.0% | 98.2% | 100.0% | 0.2% |
| Fracture | 2.6% | 95.2% | 91.5% | 1.7% |

For effusion, when B's true AUC is 0.86 versus A's 0.85, filtering lowers selection error from 100.0% to 3.8%. When A is better by the same amount, filtering raises error from 0.0% to 80.5%. Some of this reversal reflects a different true ordering among retained cases. The [paired contrasts](results/v1.4/simulation-paired-contrasts.csv) give paired MCSEs and valid denominators.

![Unequal AUC misselection](figures/v1.4/unequal-auc-misselection.png)

### Specified sensitivities and Monte Carlo precision

| Equal-AUC sensitivity | P(A) range, full | P(A) range, retained | Findings P(A)>50%, full /12 | Retained /12 |
| --- | --- | --- | --- | --- |
| no_inheritance | 47.1%–51.7% | 46.9%–51.5% | 5 | 4 |
| weak_inheritance | 38.9%–100.0% | 3.2%–67.9% | 10 | 2 |
| strong_inheritance | 16.4%–100.0% | 0.0%–80.1% | 10 | 2 |
| swap_training_groups | 0.0%–70.7% | 23.7%–99.7% | 2 | 10 |
| truth_favors_group1 | 26.6%–100.0% | 0.0%–67.6% | 10 | 1 |
| truth_favors_group2 | 34.2%–100.0% | 2.5%–82.0% | 10 | 4 |
| weak_truth_alignment | 35.9%–100.0% | 0.5%–76.0% | 10 | 3 |
| strong_truth_alignment | 23.5%–100.0% | 0.0%–78.1% | 10 | 2 |
| lower_prevalence | 32.5%–100.0% | 0.4%–70.0% | 10 | 2 |
| higher_prevalence | 32.5%–100.0% | 0.6%–81.0% | 10 | 3 |

Changing the assumed truth and prevalence changes the size and sometimes the direction of the selection effect across the 12 findings.

All 156 cells completed with valid reference and synthetic-truth AUCs in all 192,000 replicates. Ranking ties are recorded separately. Monte Carlo standard errors for selection probabilities are at most 1.12 percentage points in the main scenarios (2,000 draws) and 1.58 points in the sensitivities (1,000 draws). See the [run record](results/v1.4/simulation-run.json) and [software checks](results/v1.4/software-checks.csv).

The [practical evidence table](results/v1.4/practical-evidence-table.csv) records aligned agreement, paired coverage, complete/retained population coverage and a use-before-validation recommendation for each finding. The [project overview](README.md#practical-use) presents a concise version.

## Original analyses under the original operational coding

The analyses below use the original definitions, including the 0.5 threshold for Yunus's known scores.

## Agreement between label sources

Pilkwang YES/NO/UNK verdicts map to positive, negative and missing. Steven's documented 0.5 and Yunus's 0.05/0.5 are missing. Dread and Lixin use a 0.5 score threshold. The scores serve as inputs to the coding rules.

Pairwise analyses use paired known observations. Fleiss kappa and the latent model use studies with known labels from all five sources for the finding. Intervals use 2,000 joint bootstrap resamples at the study level.


|Finding          | Complete studies|Fleiss kappa |95% bootstrap interval |
|:----------------|----------------:|:------------|:----------------------|
|ACL              |             3873|0.794        |0.779 to 0.810         |
|MCL              |             3863|0.660        |0.638 to 0.682         |
|Medial Meniscus  |             3987|0.795        |0.781 to 0.807         |
|Lateral Meniscus |             3808|0.758        |0.740 to 0.776         |
|Medial OA        |             3020|0.761        |0.744 to 0.777         |
|Lateral OA       |             2665|0.733        |0.714 to 0.751         |
|PF OA            |             3329|0.764        |0.749 to 0.781         |
|Effusion         |             3856|0.517        |0.499 to 0.535         |
|Synovitis        |              573|0.390        |0.325 to 0.453         |
|Baker's          |             2164|0.708        |0.689 to 0.729         |
|Contusion        |             2453|0.605        |0.583 to 0.626         |
|Fracture         |             1306|0.868        |0.845 to 0.889         |

For example, fracture agreement is high, while synovitis has much lower agreement and only 573 complete studies.

![Pairwise Cohen kappa](figures/F5_label_agreement.png)

![Unknown label proportions](figures/F5b_unknown_labels.png)

The [agreement summaries](results/T4_agreement.csv) give Cohen kappa, PABAK, apparent positive and unknown fractions, Fleiss kappa, and joint and phi correlations for disagreements with the leave-one-source-out majority. [Source denominators](results/T4_denominators.csv) and [paired denominators](results/T4_pair_denominators.csv) accompany them.

The [threshold and missing-label sensitivities](results/T4_sensitivity.csv) use score thresholds of 0.3 and 0.7 and recode documented unknowns as negative or positive.

## Similarity between sources: exploratory clustering

After inspecting the pairwise agreement heatmap, I chose a two-group cut using [average linkage](https://stat.ethz.ch/R-manual/R-devel/library/stats/html/hclust.html) and `1 - mean(Cohen kappa)` across the 12 equally weighted findings. The same groups emerge using median kappa or restricting mean kappa to five-source-complete cases for each finding. All 1,000 joint study-bootstrap resamples retain the two-group partition.

![Post-hoc source clustering](figures/F5c_source_clusters.png)

The 12-finding mean pairwise kappas are 0.955 for Steven/Pilkwang, 0.881 for Steven/Lixin, 0.865 for Pilkwang/Lixin, and 0.793 for Dread/Yunus. Kappa reaches at least 0.9 in 10, 9 and 7 of 12 findings for the three pairs in the first group, respectively.


|Finding   |Pair              | Paired known|Kappa |95% bootstrap interval |
|:---------|:-----------------|------------:|:-----|:----------------------|
|Effusion  |Dread / Lixin     |         4349|0.377 |0.358 to 0.398         |
|Effusion  |Dread / Pilkwang  |         3917|0.325 |0.307 to 0.345         |
|Effusion  |Dread / Steven    |         3919|0.330 |0.311 to 0.349         |
|Effusion  |Dread / Yunus     |         3874|0.894 |0.878 to 0.910         |
|Effusion  |Pilkwang / Lixin  |         3917|0.970 |0.962 to 0.978         |
|Effusion  |Pilkwang / Yunus  |         3858|0.311 |0.292 to 0.330         |
|Effusion  |Steven / Lixin    |         3919|0.973 |0.966 to 0.980         |
|Effusion  |Steven / Pilkwang |         3913|0.989 |0.983 to 0.993         |
|Effusion  |Steven / Yunus    |         3861|0.315 |0.296 to 0.334         |
|Effusion  |Yunus / Lixin     |         3874|0.321 |0.302 to 0.341         |
|Synovitis |Dread / Lixin     |         4349|0.304 |0.272 to 0.338         |
|Synovitis |Dread / Pilkwang  |          678|0.309 |0.254 to 0.365         |
|Synovitis |Dread / Steven    |          701|0.391 |0.337 to 0.448         |
|Synovitis |Dread / Yunus     |          839|0.736 |0.687 to 0.781         |
|Synovitis |Pilkwang / Lixin  |          678|0.866 |0.815 to 0.912         |
|Synovitis |Pilkwang / Yunus  |          599|0.252 |0.195 to 0.309         |
|Synovitis |Steven / Lixin    |          701|0.931 |0.896 to 0.962         |
|Synovitis |Steven / Pilkwang |          605|1.000 |1.000 to 1.000         |
|Synovitis |Steven / Yunus    |          589|0.275 |0.217 to 0.335         |
|Synovitis |Yunus / Lixin     |          839|0.507 |0.454 to 0.561         |

Effusion within-group kappa is 0.894–0.989, versus 0.311–0.377 between groups. For synovitis, Dread/Yunus kappa is 0.736 and Yunus/Lixin reaches 0.507. For Steven/Pilkwang, all 605 paired known synovitis labels agree after binarization, yielding kappa of 1 and an empirical bootstrap interval of [1, 1].

The [publisher descriptions](analysis/SOURCE_AUDIT.md#post-hoc-provenance-review-2026-10-29) explain the threshold difference between Pilkwang's YES verdict and Yunus's mild score. They also document Steven's later v4 blend with Lixin. The primary analysis uses Steven's original v1 file.

[Cluster pair summaries](results/T5_clusters.csv), [memberships](results/T5_membership.csv) and [finding-specific denominators](results/T5_focus.csv) provide the aggregate record.

## Testing a no-gold-standard model

The model has two latent report-state classes and five conditionally independent Bernoulli indicators. Beta(2,2) accuracy priors and Beta(1,1) prevalence priors are constrained to a positive average Youden index to orient the classes. Four chains start with 6,000 iterations and 2,000 warmup, with one prespecified extension to 12,000/4,000. The [posterior package diagnostics](https://mc-stan.org/posterior/reference/diagnostics.html) use rank-normalized R-hat and bulk/tail ESS. Accuracy-prior sensitivities are Beta(1,1) and Beta(4,2).

Of 12 primary fits, **11 pass** R-hat <1.01 and bulk/tail ESS ≥400. Synovitis fails after extension (maximum R-hat 1.528, minimum bulk ESS 7.1). Its pooled quantiles are included as sampler diagnostics. Synovitis chains converge under the more optimistic sensitivity prior.

For each of the 11 converged primary fits, **0 of 2,000 posterior predictive replicates** reached the observed response-pattern discrepancy. The discrepancy is a Pearson-type pattern statistic with expected count +0.5 in the denominator. Many parameters approach their boundaries.

![Posterior predictive misfit](figures/F6_model_misfit.png)

The predictive checks challenge the combination of a common binary target and conditionally independent errors.

The [parameter-draw summaries](results/T6_latent_parameters.csv), [predictive checks](results/T6_predictive_checks.csv) and [response-pattern summaries](results/T6_pattern_checks.csv) document the misfit. The correction simulation uses the original analysis plan's parameter grid.

## How label errors bias AUC

The original plan specified four simulation cells with sample sizes of 58 and 977 and label-error dependence rho of 0 and 0.2. True AUCs are 0.90 and 0.91, prevalence is 0.15, Se=Sp=0.85, and paired-score residual correlation is 0.8. Rho denotes the latent Gaussian correlation between each score residual and the label-generating residual, conditional on the true class.

Each cell has 2,000 replicates and 399 paired bootstrap resamples per interval. An interval requires at least 80% valid resamples. All cells meet bias MCSE <0.005 for the implemented estimands and methods. [Generating-mechanism checks](results/T7_dgm.csv) report realized marginal parameters.

Under score-independent misclassification,

`AUC_imperfect = 0.5 + (PPV + NPV - 1) × (AUC_true - 0.5)`.

The oracle correction treats sensitivity, specificity and prevalence as known, with a scale factor of 0.4698 in this scenario. It retains the full range of corrected estimates, including values outside [0, 1]. The expert comparator is an independent, perfectly labelled synthetic sample of size 58.


|   n| rho|Method            |Bias    |Bias MCSE |Empirical SD |95% CI coverage |Out of range |
|---:|---:|:-----------------|:-------|:---------|:------------|:---------------|:------------|
|  58| 0.0|Naive             |-0.2115 |0.0020    |0.0885       |23.8%           |0.0%         |
|  58| 0.0|Oracle correction |0.0012  |0.0042    |0.1885       |92.9%           |30.0%        |
|  58| 0.2|Naive             |-0.1513 |0.0018    |0.0796       |48.1%           |0.0%         |
|  58| 0.2|Oracle correction |0.1294  |0.0038    |0.1695       |84.4%           |59.2%        |
| 977| 0.0|Naive             |-0.2124 |0.0005    |0.0210       |0.0%            |0.0%         |
| 977| 0.0|Oracle correction |-0.0006 |0.0010    |0.0447       |94.5%           |1.2%         |
| 977| 0.2|Naive             |-0.1522 |0.0004    |0.0183       |0.0%            |0.0%         |
| 977| 0.2|Oracle correction |0.1274  |0.0009    |0.0391       |12.4%           |75.7%        |

At rho=0, increasing n from 58 to 977 reduces the corrected estimator's SD from **0.1885 to 0.0447**, with little remaining bias. At rho=0.2 and n=977, the same formula has bias **+0.1274** (MCSE 0.0009) and **12.4%** coverage (MCSE 0.74 percentage points). It returns values outside [0, 1] in **75.7%** of replicates, a consequence of applying the correction under score-dependent errors.

![AUC bias under two error mechanisms](figures/F7_auc_bias.png)

The independent expert n=58 estimator has little mean bias, with percentile-bootstrap coverage of **84.9–86.5%** at a nominal 95%. The [simulation results](results/T7_simulation.csv) give bias, RMSE, precision, conditional coverage, interval failures and MCSEs for both model AUCs and their paired difference.

At rho=0, strict correct ordering of the 0.90/0.91 models rises from **53.65%** at n=58 to **66.05%** at n=977 (MCSE approximately 1.1 percentage points). A common positive correction factor rescales the AUC difference and preserves its sign. [Ordering outputs](results/T7_ordering.csv) include ties and reversals.

![Synthetic model-ordering probabilities](figures/F7b_model_ordering.png)

## Small expert samples: an exploratory interval comparison

The original simulations used 399 percentile-bootstrap resamples. The exploratory comparison uses **4,000 additional, perfectly labelled synthetic samples** with n=58, prevalence 0.15 and true AUC 0.90. Each method uses the same samples, and the 399-resample calculation uses the first 399 of 1,999 draws.

DeLong variance uses case/control placements and agrees with [pROC](https://cran.r-project.org/web/packages/pROC/refman/pROC.html). Normal intervals are clipped to [0, 1], and logit-delta intervals apply a transformation using the same variance. Both use asymptotic approximations. DeLong requires at least two observations in each class. The logit interval is undefined at a boundary AUC or with zero variance. Bootstrap intervals require 80% valid resamples.


|Method         | Valid intervals|Coverage (valid) |Coverage MCSE (pp) |Successful coverage (all) |Failure rate |Mean width |
|:--------------|---------------:|:----------------|:------------------|:-------------------------|:------------|:----------|
|bootstrap_399  |            3996|86.09%           |0.55               |86.00%                    |0.100%       |0.203      |
|bootstrap_1999 |            3996|86.49%           |0.54               |86.40%                    |0.100%       |0.204      |
|delong_normal  |            3996|83.16%           |0.59               |83.08%                    |0.100%       |0.194      |
|delong_logit   |            3975|92.63%           |0.41               |92.05%                    |0.625%       |0.228      |

![Post-hoc interval sensitivity](figures/F8_interval_sensitivity.png)

Increasing bootstrap draws raises coverage over all attempts by **0.40 percentage points** (paired MCSE 0.19 pp). Logit intervals raise it by **6.05 pp** (paired MCSE 0.48 pp), to **92.05% across all attempts** and 92.63% among valid intervals. Ordinary DeLong covers in 83.16% of valid intervals.

The samples average 8.74 positives (central 95% range 4–14). Four samples have fewer than two positives and 21 have boundary AUC or zero DeLong variance. The logit method therefore fails in 25/4,000 attempts, and each other method fails in 4/4,000. All-attempt coverage includes those failures in the denominator.

The [interval-method results](results/T8_interval_sensitivity.csv) include paired MCSEs and width; [sample diagnostics](results/T8_sample_diagnostics.csv) record class counts and boundary cases.

## Limitations

The study measures agreement between report-derived labels. Estimating imaging accuracy or shared report-to-image errors requires an independent reference. Incomplete source documentation leaves the extent of expert-panel tuning and label reuse uncertain. Only Pilkwang and Yunus document enough detail for alignment.

A common underlying state can generate high marginal agreement even with conditionally independent errors. Different label definitions and shared extraction errors are also plausible contributors to model misfit. Clustering describes source similarity under the original coding.

Missing labels change the case mix across comparisons. If patients contributed multiple exams, resampling study identifiers may understate uncertainty. Simulated selection and coverage depend on the assumed truth and error mechanisms.

The v1.4 definition-alignment and majority-vote analyses are exploratory. The v1.4 plan was finalized locally before execution and published afterward.

## Reproduction and references

See the [R execution guide](analysis/README.md), [software checks](analysis/CHECKS.md), [method references](analysis/SAP.md#references) and [v1.4 run record](results/v1.4/simulation-run.json). The repository contains aggregate tables and figures.
