# Image2Biomass: Validation Across Split Designs

My published notebook contains an EVA02/timm image-regression baseline for five biomass targets, trained with log-transformed targets and a weighted loss. The same notebook loops through four predefined fold designs and reports weighted R² on the original target scale.

## Validation Results

| Fold CSV setting | Mean of five best-fold weighted R² values |
| --- | --- |
| Random | 0.6820 |
| NDVI | 0.6697 |
| Sampling date | 0.5774 |
| Species | 0.4881 |

The original Kaggle run recorded these values. [Per-fold scores, selected epochs and split details](../../results/image2biomass.md).

## Source and Contribution

[Original Kaggle notebook](https://www.kaggle.com/code/handudu/1-train-baseline-demo), version ID `277387301`. I adapted the baseline from Kaggle kernel `99732107` and contributed to the validation split design.
