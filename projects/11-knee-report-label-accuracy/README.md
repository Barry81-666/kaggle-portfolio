# Knee Diagnostic Labels Without a Gold Standard

Medical AI models are often trained and evaluated using labels extracted from radiology reports. How much does disagreement between report-derived labels reflect different definitions, and how can those labels distort model evaluation? I compare five public label sets covering **4,349 knee MRI studies and 12 findings**, then simulate how shared label errors affect model evaluation.

## Three findings

**1. Aligning definitions resolves most of the observed disagreement between Pilkwang and Yunus.** Yunus's mild code **0.25** counted negative under the original **0.5 threshold**, while Pilkwang's YES verdict included affirmed mild findings. Aligning both sources on the **same paired cases** raises effusion agreement from **60.2% to 99.5%** (κ **0.31 to 0.99**) and synovitis agreement from **68.4% to 98.7%**. The two sources belonged to different groups under the original coding.

![Documented definition alignment](figures/v1.4/definition-alignment.png)

**2. Majority-vote references can favour models sharing the majority's labelling style.** With equal true AUCs, direct majority favours the model that shares the Steven/Pilkwang/Lixin labelling style in **10/12 findings**. The other model is favoured for both meniscus findings. With no inherited style, selection is near **50%**. Swapping the inherited styles reverses the direction. Group-agreement filtering discards **8%–41%** of complete cases and can change the true model ordering among retained cases.

![Direct-majority selection controls across all findings](figures/v1.4/majority-style-controls.png)

**3. AUC correction breaks down when label errors depend on model scores.** In the original score-dependent scenario at n=977, correction using known error parameters has bias **+0.127** and nominal 95% interval coverage of **12.4%**. The same correction removes most bias when label errors are independent of scores conditional on the true class.

## Practical use

The table gives Pilkwang–Yunus agreement on aligned report findings and the share of studies with a label from both sources.

| Finding | Aligned agreement | Paired coverage (n/4,349) | Before use |
| --- | ---: | ---: | --- |
| ACL | 99.2% | 3,887 (89.4%) | Validate against an independent reference. |
| MCL | 99.4% | 3,890 (89.4%) | Specify mild/grade-1 inclusion. |
| Medial Meniscus | 97.0% | 3,990 (91.7%) | Define the report target; adjudicate residual disagreements. |
| Lateral Meniscus | 98.0% | 3,817 (87.8%) | Define the report target; adjudicate residual disagreements. |
| Medial OA | 98.4% | 3,035 (69.8%) | Specify mild OA inclusion. |
| Lateral OA | 97.6% | 2,690 (61.9%) | Specify mild OA inclusion. |
| PF OA | 98.3% | 3,356 (77.2%) | Separate report presence from imaging grade. |
| Effusion | 99.5% | 3,858 (88.7%) | Include trace/mild only when target-appropriate. |
| Synovitis | 98.7% | 599 (13.8%) | Address substantial missingness and mild inclusion. |
| Baker's | 98.8% | 2,195 (50.5%) | Check missingness and selected-sample coverage. |
| Contusion | 91.0% | 2,633 (60.5%) | Review the remaining 9% disagreement. |
| Fracture | 99.4% | 1,485 (34.1%) | Address missingness despite high paired agreement. |

## Limitations

Only Pilkwang and Yunus document enough detail for definition alignment. Missing labels and repeated exams can affect coverage and uncertainty. Imaging accuracy requires an independent reference, and the simulations depend on assumptions about truth and inherited score errors. The v1.4 definition-alignment and majority-vote analyses are exploratory.

## Report and reproduction

The [full report](report.md) contains all scenarios, filtering results, denominators and Monte Carlo uncertainty. [R guide](analysis/README.md) · [v1.4 reproduction](analysis/v1.4/RUN.md) · [public label sources](analysis/SOURCE_AUDIT.md) · [aggregate results](results/).

Dread, Steven, Pilkwang, Yunus and Lixin published the five label datasets used in this study. [Dataset versions and credits](analysis/SOURCE_AUDIT.md).
