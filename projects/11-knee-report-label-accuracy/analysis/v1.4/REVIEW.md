# v1.4 exploratory analysis: definition alignment and consensus-reference model selection

**Exploratory analysis supplement, 2026-10-29.**

The v1.4 plan was finalized locally before execution and published in full afterward. [Publication record](FREEZE_DEVIATION.md)

Five public report-label sources share 4,349 studies. Applying the same definition to two sources substantially increases agreement on the same studies. In simulations based on the five sources’ original labels, majority-vote evaluation can favor a model that shares the labeling style of one source group.

## 1. Report-label definitions

The mappings use the publishers’ label definitions. [Definition mapping](DEFINITION_MAPPING.md) · [120-row map](definition-map.csv) · [Source documentation](source-documents.csv) · [Exploratory plan](SAP-v1.4.md)

| Source | Any affirmed abnormality | Moderate or greater | Permitted use |
| --- | --- | --- | --- |
| Pilkwang | YES=1; NO=0; UNK=missing | Not documented | Primary paired agreement |
| Yunus | 0.25/0.55/0.90–1=1; 0=0 | 0.55/0.90–1=1; 0/0.25=0 | Both report targets; 0.05/0.50/undocumented=missing |
| Steven full/v1 | Positive definition not documented | Not documented | Original operational sensitivity/context only |
| Dread | Not documented sufficiently | Not documented | Original operational sensitivity/context only |
| Lixin | Description empty | Not documented | Original operational sensitivity/context only |

For each of the twelve findings, Pilkwang and Yunus support paired agreement for any affirmed abnormality. Yunus also supports a moderate-or-greater positive fraction. The five-source simulation uses the original operational codes.

The any-affirmed target includes mild/trace findings, excludes explicit denials, and retains unmentioned/uncertain as missing. Three Yunus entries have undocumented numeric codes (one 0.40 and two 0.75) and are treated as missing. Yunus’s moderate-or-greater positive fraction is identical under both codings on the fixed known samples.

## 2. Observed changes on identical before/after samples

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

All change estimates have 2,000 valid joint study-bootstrap draws. Pilkwang's verdict coding is unchanged. The principal change is that Yunus's documented mild code 0.25 becomes positive. For effusion, disagreement falls from 39.8% to 0.5%; for synovitis from 31.6% to 1.3%. Contusion retains the largest residual disagreement, about 9%. [Study limitations](../../report.md#limitations)

![Paired definition alignment](../../figures/v1.4/definition-alignment.png)

Full positive-fraction changes and known/excluded counts are in [paired changes](../../results/v1.4/alignment-paired-changes.csv) and [denominators](../../results/v1.4/alignment-denominators.csv). The [five-source context table](../../results/v1.4/nonharmonized-five-source-context.csv) applies the documented mapping to Pilkwang and Yunus.

## 3. Simulation scenarios

G1 = Steven/Pilkwang/Lixin; G2 = Dread/Yunus. Model A inherits G1’s label style and model B inherits G2’s, except in the swap scenario. The generator preserves each finding’s original five-source complete-case joint label-pattern distribution in expectation. The scenario assumptions specify truth and score-error relationships, and the score construction sets each model’s full-population true AUC exactly.

The three primary scenarios are A/B true AUC = **0.85/0.85**, **0.86/0.85**, and **0.85/0.86**, with inheritance variance 0.5, equal group weight in the truth mechanism, truth slope 4, and prevalence multiplier 1. Each has 2,000 replicates per finding. Ten sensitivity scenarios (1,000 replicates each) vary inheritance, swap the inherited group, and vary the assumed truth mechanism/prevalence. See [all 13 scenario rows](SIMULATION_SCENARIOS.md) and [exact generator](SAP-v1.4.md#5-empirically-constrained-simulation-generator).

Calibration uses the original complete-label subset, with 573–3,987 studies per finding from the 4,349-study cohort. The prevalence anchor is a simulation input. The groups came from clustering the original codes, so differences in how sources define a positive label may contribute to the clusters.

## 4. Equal underlying quality: which model gets selected?

Both full-population true AUCs are 0.85. P(A) measures selection preference. Ref ΔAUC is A minus B against the reference; truth ΔAUC is against simulated truth on the same retained cases. Retained n in the table is the observed calibration count; simulated mean n and MCSE are separately reported in [DGM summaries](../../results/v1.4/simulation-dgm.csv).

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

Direct majority favors the model that learned the Steven/Pilkwang/Lixin labelling style in **10 of 12 findings**, but favors B for both menisci. Under the primary effusion scenario, A is selected in all 2,000 direct-majority replicates despite equal true AUC; after retaining only group-agreement cases, A is selected 8.4% of the time. These frequencies are conditional on the simulation assumptions.

Filtering retains 58.7%–91.8% of the complete-label subset, hence abstains on 8.2%–41.3%. For effusion it retains 2,262 of 3,856 complete cases; for synovitis 354 of 573, only 8.1% of the original 4,349 studies. G2 ties and between-group disagreement are reported separately in [cohort calibration](../../results/v1.4/simulation-cohort.csv).

![Equal true AUC selection](../../figures/v1.4/equal-auc-selection.png)

**Common-sample result:** on retained cases the five-source majority label and group-agreement label are identical. Their AUCs and chosen models are therefore identical. Exhaustive checks over all 32 patterns and per-draw checks found zero violations. The full and retained results therefore differ through case mix and sample size.

## 5. AUC distortion and filtering's selection effect

The following is mean(reference AUC − synthetic-truth AUC) on identical evaluated cases, in the equal-true-AUC scenario. It isolates label-reference distortion from population selection. Exact MCSEs and valid denominators are in [the complete summary](../../results/v1.4/simulation-summary.csv).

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

For example, effusion's full-sample reference AUC is biased by about +0.050 for A and −0.099 for B. Filtering reduces the difference to about +0.030/+0.031 label-reference bias and changes the conditional true AUCs. The output tables report `selection_effect = truth AUC on evaluated cases − full-population target` and `total_bias = label_bias + selection_effect`; this decomposition was checked per replicate.

![AUC label-reference bias](../../figures/v1.4/auc-label-bias.png)

## 6. When one model has higher true AUC in the simulated full population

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

For effusion, when B's true AUC is 0.86 versus A's 0.85, error falls from 100.0% to 3.8%; when A is better by the same amount, error rises from 0.0% to 80.5%. Some of this reversal reflects a different conditional true ordering after selection. The contrasts pair methods within each replicate. [Paired MCSEs and denominators](../../results/v1.4/simulation-paired-contrasts.csv)

![Unequal AUC misselection](../../figures/v1.4/unequal-auc-misselection.png)

## 7. Sensitivity analysis and precision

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

The ranges span twelve findings. With zero inheritance, P(A) stays near 50% (47.1%–51.7% full and 46.9%–51.5% retained). Swapping model-group inheritance reverses the broad direction. Changes in the truth assumptions affect magnitudes and sometimes directions.

All **156 cells and 192,000 attempted replicates** completed with valid reference and synthetic-truth AUCs. Ranking ties are counted separately. The maximum probability MCSE is about 1.12 percentage points for 2,000-draw scenarios and 1.58 points for 1,000-draw scenarios. [Run record](../../results/v1.4/simulation-run.json) · [Software checks](../../results/v1.4/software-checks.csv)

## 8. Agreement, coverage and next steps by finding

| Finding | After alignment | Paired coverage of 4,349 | Practical next step |
| --- | --- | --- | --- |
| ACL | 99.2% | 89.4% | Use the documented any-affirmed map for report-label work; reserve clinical validation for an independent reference. |
| MCL | 99.4% | 89.4% | Resolve mild/grade-1 inclusion before pooling; the original apparent disagreement largely disappears for this pair. |
| Medial Meniscus | 97.0% | 91.7% | Specify what counts as an affirmed abnormality; adjudicate residual disagreements before interpreting accuracy. |
| Lateral Meniscus | 98.0% | 87.8% | Specify what counts as an affirmed abnormality; adjudicate residual disagreements before interpreting accuracy. |
| Medial OA | 98.4% | 69.8% | Include mild OA only if it matches the study target; do not infer an image-based grade from report agreement. |
| Lateral OA | 97.6% | 61.9% | Include mild OA only if it matches the study target; do not infer an image-based grade from report agreement. |
| PF OA | 98.3% | 77.2% | Declare the severity threshold before model evaluation; the shared report target differs from clinical grading. |
| Effusion | 99.5% | 88.7% | Make trace/mild effusion inclusion explicit; this definition change explains most pairwise disagreement. |
| Synovitis | 98.7% | 13.8% | Define mild inclusion and address missingness; only 599 studies support this paired comparison. |
| Baker's | 98.8% | 50.5% | Use an explicit presence target and quantify missingness; known pairs cover only about half the cohort. |
| Contusion | 91.0% | 60.5% | Prioritize review of residual discordance: about 9% remains even after the documented mapping. |
| Fracture | 99.4% | 34.1% | High agreement holds on a selected 1,485-study subset; preserve unknowns and validate independently. |

The CSV also includes complete-case and retained-cohort coverage. [Download per-finding results](../../results/v1.4/practical-evidence-table.csv)

## Reproduction

The alignment scripts check source hashes and reproduce the original agreement estimates and complete binary-pattern counts. [Run instructions and output definitions](RUN.md)
