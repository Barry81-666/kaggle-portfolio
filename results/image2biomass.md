# Image2Biomass: Historical Validation Results

The tables use the logs from [my Kaggle notebook](https://www.kaggle.com/code/handudu/1-train-baseline-demo), version **277387301**. Cell and output indices are zero-based.

The notebook uses `eva02_base_patch14_448`, 448-pixel images, batch size 8, initial learning rate 0.0001 and up to 20 epochs with early stopping. Five biomass targets are log1p-transformed for training; validation weighted R² is calculated after transforming predictions back to the original scale. The weights are 0.1 / 0.1 / 0.1 / 0.2 / 0.5 in the notebook's target order. The main loop trains the base model.

| Fold setting | Input fold CSV | Reported mean of five best-fold weighted R² | Summary output in cell 5 |
| --- | --- | --- | --- |
| Random | `folds_by_random.csv` | 0.6820 | 265 |
| NDVI | `folds_by_Pre_GSHH_NDVI.csv` | 0.6697 | 489 |
| Sampling date | `folds_by_Sampling_Date.csv` | 0.5774 | 699 |
| Species | `folds_by_Species.csv` | 0.4881 | 871 |

## Per-Fold Record

| Setting | Fold | Best weighted R² | Selected epoch | Output in cell 5 |
| --- | --- | --- | --- | --- |
| random | 0 | 0.7329 | 20 | 57 |
| random | 1 | 0.5653 | 18 | 111 |
| random | 2 | 0.6499 | 7 | 143 |
| random | 3 | 0.7865 | 19 | 203 |
| random | 4 | 0.6751 | 15 | 263 |
| NDVI | 0 | 0.6827 | 11 | 307 |
| NDVI | 1 | 0.6226 | 9 | 349 |
| NDVI | 2 | 0.7179 | 13 | 401 |
| NDVI | 3 | 0.6334 | 10 | 439 |
| NDVI | 4 | 0.6919 | 12 | 487 |
| Date | 0 | 0.6696 | 18 | 543 |
| Date | 1 | 0.4645 | 8 | 579 |
| Date | 2 | 0.6651 | 17 | 637 |
| Date | 3 | 0.4763 | 3 | 657 |
| Date | 4 | 0.6115 | 10 | 697 |
| Species | 0 | 0.5344 | 10 | 743 |
| Species | 1 | 0.4750 | 4 | 767 |
| Species | 2 | 0.7025 | 18 | 821 |
| Species | 3 | 0.5363 | 5 | 851 |
| Species | 4 | 0.1926 | 2 | 869 |

## Interpretation

The sampling-date and species settings had lower mean scores than the random setting. The fold assignments are private, so group separation, fold sizes and sample overlap are unknown.

Each fold’s best epoch was selected on that same validation fold. The summary gives equal weight to the five fold-level scores.

[Structured values and source locations](image2biomass.json) · [Selected log lines](image2biomass-selected-log.txt) · [Project overview](../projects/03-image2biomass/)
