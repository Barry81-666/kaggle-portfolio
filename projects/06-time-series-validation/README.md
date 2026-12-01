# Time Series Validation for Tactical Allocation

My published notebook records a historical rolling-window experiment that fits models and searches training-window lengths and allocation multipliers using time-ordered validation.

## Source

[Original Kaggle notebook](https://www.kaggle.com/code/handudu/base-noleak-val-local), version ID `279919839`.

## Model Selection

The notebook selects the window length and allocation multiplier on the same validation grid used to report the maximum validation score.
