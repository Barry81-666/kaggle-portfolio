# Public label sources

The source review on 2026-10-28 covered publisher descriptions, attribution and file schemas. [datasets.csv](datasets.csv) records files and versions for 11 candidate sources. [discovery.csv](discovery.csv) lists 35 search hits, including weights and other ancillary files.

## Label datasets

| Source | Publisher license | Selected file and role |
| --- | --- | --- |
| [Dread](https://www.kaggle.com/datasets/dreaddevelopment/rsna-knee-labels), v3 | CC0 | 4,349 rows, ID and 12 scores. Original extraction. The publisher describes a Gold58 exclusion. Primary source. |
| [JEV](https://www.kaggle.com/datasets/riadmohamed42/jev-knee-labels), v5 | CC0 | 4,407 rows, ID and 12 scores. Steven/Pilkwang ancestry and expert-panel tuning. Secondary source. |
| [flight](https://www.kaggle.com/datasets/flight0234/rsna-knee-hybrid-report-labels), v1 | CC0 | 4,407 rows, ID, 12 scores and 12 confidence fields. Steven v4 with Pilkwang fracture labels chosen using expert-panel performance. Secondary source. |
| [Steven](https://www.kaggle.com/datasets/stevenleehans/rsna-knee-llm-report-labels), v6 | CC0 | Original full/v1 file, 4,407 rows, ID and 12 scores. Primary source. The release also contains derivative v2 and v4 files. |
| [Pilkwang](https://www.kaggle.com/datasets/pilkwang/rsna-knee-llm-labels), v1 | CC0 | 4,406 rows, ID, 12 scores, confidence fields and verdicts. Primary source. |
| [11-label fusion](https://www.kaggle.com/datasets/omerzalman/rsna-knee-11-label-evidence-fusion), v2 | CC BY-NC 4.0 | The publisher reports 4,407 studies and 11 findings, omitting synovitis. The attribution file describes report sources, MRI readers and expert-panel development. The source review used publisher metadata. |

Yunus's report extraction and Lixin's GPT extraction each have 4,407 rows, IDs and 12 scores, with publisher-listed CC0 licenses. Both are primary sources. The source review also covered a four-source merge and a consensus release as derivative sources. Qwen is listed as a candidate based on public CC0 metadata.

## Inputs used in the analysis

The label comparison uses the five original extraction files in [source_files.csv](../results/source_files.csv). That manifest lists public versions, URLs and SHA-256 file hashes. The five-source intersection contains 4,349 study identifiers. The downloader retrieves the five selected label CSVs and their metadata and checks allowed ID, score, confidence and verdict fields.

The original coding thresholds Dread and Lixin at 0.5 and uses Pilkwang's YES/NO/UNK verdicts. Steven's documented 0.5 and Yunus's 0.05/0.5 values are unknown. The [analysis plan](SAP.md) and [label analysis code](R/21_label_analysis.R) give the original coding rules. The [v1.4 mapping](v1.4/DEFINITION_MAPPING.md) documents exploratory definition alignment.

## External references

The [pinned competition write-up](https://github.com/TaeyanG4/rsna-knee-abnormality-detection/blob/3f79eae93147c303f788e07144f590ace092edb0/README.md) documents source ancestry and reports aggregate findings. [parameters.csv](parameters.csv) records the provenance and status of those external values.

[RSNA's announcement](https://www.rsna.org/news/2026/august/ai-challenge-knee-mri) describes the challenge. An [independent public project](https://github.com/homeshwarnelakurthi/RSNA-Knee-Abnormality-Detection) reports a difference between random and grouped validation.

## Post-hoc provenance review, 2026-10-29

After seeing the agreement heatmap, I revisited the publisher descriptions to compare how the selected files define findings and where the source descriptions document file reuse.

| Primary source and file | Publisher description | Relevance to this analysis |
| --- | --- | --- |
| [Steven](https://www.kaggle.com/datasets/stevenleehans/rsna-knee-llm-report-labels), `llm_labels_full.csv` | The release credits Pilkwang's baseline and other contributors and describes expert-panel benchmarking. Later v2 and v4 files add rules, and v4 explicitly blends v2 with Lixin. | The analysis uses the original v1 file. The publisher documents file reuse for the later blend. |
| [Pilkwang](https://www.kaggle.com/datasets/pilkwang/rsna-knee-llm-labels), `report_labels_v2.csv` | The original-language extraction provides YES/NO/UNK verdicts and separate severity information. YES denotes an asserted finding. | YES includes affirmed mild findings. The v1.4 alignment uses the verdicts directly. |
| [Yunus](https://www.kaggle.com/datasets/yunusgmsoy/rsna-knee-llm-report-labels), `yunus_llm_labels.csv` | The publisher describes a Gemini Flash extraction and expert-panel benchmarking. Mild/trace scores are 0.25, moderate 0.55, uncertain 0.50 and unmentioned 0.05. | Mild/trace is negative under the original 0.5 threshold and positive under the v1.4 shared definition. |
| [Dread](https://www.kaggle.com/datasets/dreaddevelopment/rsna-knee-labels), `labels_llm_soft.csv` | The publisher describes soft scores extracted from reports by an LLM. | The reviewed description leaves severity, abstention and upstream-label ancestry unspecified. |
| [Lixin](https://www.kaggle.com/datasets/lixin73/rsna-knee-llm-report-labels-sol56), `labels_llm_gpt56sol.csv` | The title names a GPT extraction. Steven's later blend credits this source. | The reviewed page leaves prompting, thresholds and file ancestry unspecified. |
