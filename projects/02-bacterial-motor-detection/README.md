# Bacterial Flagellar Motor Localization

My published inference notebook combines YOLO-family detections across tomogram slices, model fusion and three-dimensional distance-based suppression. Some augmentation branches are commented out in the source.

## Source and Competition Role

[Original Kaggle notebook](https://www.kaggle.com/code/handudu/p1-1-0-65-74d43e), version ID `243588125`. Based on Kaggle kernel `84148436`.

**My role in the competition:** Prepared slice-level training data and local validation, trained YOLO-family detectors, and built multi-model fusion with 3D non-maximum suppression.

## Runtime Requirements

Inference requires multiple model checkpoints and three inputs marked private in the source snapshot.
