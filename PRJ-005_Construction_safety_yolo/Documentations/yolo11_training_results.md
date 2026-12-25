# YOLO11 Training Results

## 1. Experiment Setup

| Setting | Baseline (No Augmentation) | Default Augmentation |
|---|---|---|
| Model | YOLO11s | YOLO11s |
| Pretrained weights | `yolo11s.pt` | `yolo11s.pt` |
| Image size | 640 | 640 |
| Batch size | 16 | 16 |
| Maximum epochs | 100 | 100 |
| Patience | 15 | 15 |
| Augmentation | Disabled | Default |
| Optimizer | AdamW (auto) | AdamW (auto) |
| Seed | 0 | 0 |

Both experiments used the same dataset splits and training settings, with augmentation as the main experimental difference.

## 2. Validation Results

### Overall Metrics

| Metric | Baseline (No Augmentation) | Default Augmentation |
|---|---:|---:|
| Precision | 0.690 | **0.894** |
| Recall | 0.707 | **0.797** |
| mAP@50 | 0.723 | **0.863** |
| mAP@50–95 | 0.389 | **0.487** |
| Best epoch | 9 | 45 |
| Training stopped | Epoch 24 | Epoch 60 |

### Per-Class Metrics

| Class | Experiment | Precision | Recall | mAP@50 | mAP@50–95 |
|---|---|---:|---:|---:|---:|
| Helmet | No Augmentation | 0.787 | 0.828 | 0.833 | 0.454 |
| Helmet | Default Augmentation | 0.881 | 0.918 | 0.932 | 0.526 |
| No-helmet | No Augmentation | 0.408 | 0.439 | 0.354 | 0.145 |
| No-helmet | Default Augmentation | 0.896 | 0.545 | 0.686 | 0.322 |
| No-vest | No Augmentation | 0.593 | 0.733 | 0.706 | 0.345 |
| No-vest | Default Augmentation | 0.905 | 0.744 | 0.841 | 0.415 |
| Person | No Augmentation | 0.800 | 0.913 | 0.909 | 0.579 |
| Person | Default Augmentation | 0.929 | 0.923 | 0.943 | 0.659 |
| Vest | No Augmentation | 0.864 | 0.624 | 0.815 | 0.423 |
| Vest | Default Augmentation | 0.857 | 0.852 | 0.911 | 0.511 |

## 3. Observations

- Default augmentation improved all four overall validation metrics.
- Precision increased from 0.690 to 0.894.
- Recall increased from 0.707 to 0.797.
- mAP@50 increased from 0.723 to 0.863.
- mAP@50–95 increased from 0.389 to 0.487.
- The `no-helmet` class showed a substantial improvement in mAP@50, from 0.354 to 0.686.
- However, `no-helmet` recall remained relatively low at 0.545, indicating that some actual objects were still missed.
- The `vest` class also showed a considerable recall improvement, from 0.624 to 0.852.
- The validation set contains only 6 images and 11 instances of `no-helmet`, so its class metrics should be interpreted cautiously.

## 4. Comparison Summary

The default augmentation experiment achieved better overall validation performance than the baseline without augmentation.

All four overall metrics improved, suggesting that the default YOLO augmentation strategy helped the model generalize better to the validation data.

The augmented model is the stronger candidate based on validation results. However, the final comparison should also consider performance on the untouched test set.

## 5. Final Test Evaluation

Both trained models were evaluated on the same untouched test split using identical evaluation settings.

**Test dataset:**
- Images: 90
- Object instances: 623
- Classes: 5

### Overall Test Metrics

| Metric | Baseline (No Augmentation) | Default Augmentation |
|---|---:|---:|
| Precision | 0.621 | **0.735** |
| Recall | 0.696 | **0.808** |
| mAP@50 | 0.642 | **0.774** |
| mAP@50–95 | 0.310 | **0.404** |

### Per-Class Test Metrics

| Class | Model | Precision | Recall | mAP@50 | mAP@50–95 |
|---|---|---:|---:|---:|---:|
| Helmet | No Augmentation | 0.671 | 0.862 | 0.809 | 0.399 |
| Helmet | Default Augmentation | 0.778 | 0.923 | 0.892 | 0.483 |
| No-helmet | No Augmentation | 0.601 | 0.377 | 0.419 | 0.113 |
| No-helmet | Default Augmentation | 0.734 | 0.576 | 0.527 | 0.177 |
| No-vest | No Augmentation | 0.345 | 0.721 | 0.464 | 0.194 |
| No-vest | Default Augmentation | 0.626 | 0.738 | 0.686 | 0.330 |
| Person | No Augmentation | 0.691 | 0.883 | 0.831 | 0.500 |
| Person | Default Augmentation | 0.779 | 0.911 | 0.891 | 0.570 |
| Vest | No Augmentation | 0.796 | 0.637 | 0.688 | 0.344 |
| Vest | Default Augmentation | 0.757 | 0.891 | 0.875 | 0.464 |

### Test Observations

- Default augmentation improved all four overall test metrics.
- mAP@50 increased from 0.642 to 0.774.
- mAP@50–95 increased from 0.310 to 0.404.
- The `no-helmet` class remained challenging, with a recall of 0.576.
- The `no-vest` class showed a considerable improvement in precision and localization performance.
- The `vest` class achieved a recall of 0.891 with default augmentation.
- Vest precision decreased slightly from 0.796 to 0.757.

### Visual Prediction Analysis

To be completed after inspecting predictions from both models on the same test images.

### Final Conclusion

The YOLO11s model trained with default augmentation achieved better overall performance on both validation and test datasets compared with the model trained without augmentation.

The test results indicate that default augmentation improved the model's ability to detect objects across the five classes. However, `no-helmet` remains a challenging class and may require further investigation, particularly regarding class imbalance and the availability of representative training examples.

The augmented model is the stronger candidate based on the current experiments.

## 6. Saved Checkpoints

| Experiment | Best Checkpoint |
|---|---|
| Baseline (No Augmentation) | `runs/baseline_no_aug-2/weights/best.pt` |
| Default Augmentation | `runs/baseline_aug/weights/best.pt` |