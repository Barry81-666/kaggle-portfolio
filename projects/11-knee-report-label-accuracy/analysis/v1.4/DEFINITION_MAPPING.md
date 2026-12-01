# v1.4 report-label definition mapping

The exploratory v1.4 mapping uses public publisher descriptions retrieved on 2026-10-28. [Source versions, URLs and descriptions](source-documents.csv)

The target is an explicitly affirmed report abnormality, including mild and trace findings. Explicit denials are negative and uncertainty remains missing. The publishers specify rules across findings, so the same mapping is applied to all twelve findings.

| Source | Any explicitly affirmed abnormality | Moderate or greater | Role |
| --- | --- | --- | --- |
| Pilkwang | YES=positive; NO=negative; UNK=missing | Numeric severity cut not documented | Primary any-affirmed alignment only |
| Yunus | 0.25, 0.55, 0.90–1=positive; 0=negative; 0.05/0.50=missing | 0.55, 0.90–1=positive; 0/0.25=negative; 0.05/0.50=missing | Both documented targets |
| Steven full/v1 | 0.5 identifies unaddressed findings, but the positive threshold for this target is not documented | Not documented | Sensitivity only |
| Dread | Not documented sufficiently | Not documented sufficiently | Sensitivity only |
| Lixin | Description empty | Description empty | Sensitivity only |

The [definition map](definition-map.csv) has one row per target, finding and source. Numeric equality uses a tolerance of 1e-8. Undocumented Yunus codes are counted as missing. Unexpected Pilkwang verdict strings stop the run.

Two sources support paired agreement for any affirmed abnormality. One supports the positive fraction for moderate-or-greater findings. The analysis uses at least three alignable sources as an eligibility threshold for a latent-class model. With three binary sources a simple conditional-independence model is just identified, with zero response-pattern degrees of freedom for assessing goodness of fit.

Paired agreement, positive fractions, sample size and discordance are compared on the same studies before and after mapping. The five-source context uses the original v1.2 codes for Steven, Dread and Lixin.
