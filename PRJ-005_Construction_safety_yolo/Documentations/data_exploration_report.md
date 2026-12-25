# Dataset Exploration Report — Construction Safety Detection

**Dataset:** Roboflow Construction Safety (v2)  
**Format:** YOLO  
**Total Images:** 1,206  
**Total Instances:** 7,724  
**Classes:** 5  
**Status:** Completed

## 1. Dataset Overview

The dataset contains five object-detection classes:

`Helmet`, `No-helmet`, `No-vest`, `Person`, `Vest`.

## 2. Dataset Split Distribution

| Split | Images | Percentage |
|---|---:|---:|
| Train | 997 | 82.67% |
| Validation | 119 | 9.87% |
| Test | 90 | 7.46% |
| **Total** | **1,206** | **100%** |

Existing dataset splits will be maintained.

## 3. Class Distribution

**Object instances per split:**

| Class | Train | Val | Test | Total |
|---|---:|---:|---:|---:|
| Helmet | 2,116 | 232 | 195 | 2,543 |
| No-helmet | 94 | 11 | 24 | 129 |
| No-vest | 741 | 90 | 61 | 892 |
| Person | 2,362 | 241 | 214 | 2,817 |
| Vest | 1,073 | 141 | 129 | 1,343 |
| **Total** | **6,386** | **715** | **623** | **7,724** |

**Key observation:** No-helmet is significantly underrepresented, accounting for only 1.47% of training instances.

**Image-level distribution:**

| Class | Train | Val | Test |
|---|---:|---:|---:|
| Helmet | 938 | 117 | 82 |
| No-helmet | 49 | 6 | 11 |
| No-vest | 390 | 52 | 31 |
| Person | 986 | 115 | 88 |
| Vest | 504 | 74 | 57 |

Only 49 training images and 6 validation images contain No-helmet, which may affect learning and the reliability of per-class evaluation.

## 4. Image Quality and Specifications

- Average resolution: 1054 × 767 pixels.
- Resolution range: 112 × 160 to 6750 × 4500 pixels (verify exact minimum-area image).
- Most common resolution: 1200 × 800 pixels (55 images).

**Visual inspection:**
- Sampled original images were visually inspected.
- Bounding boxes and class labels were visually checked.
- The inspected objects were recognizable, with generally accurate-looking annotations.
- Some small images exhibited slight blurriness but remained usable.

## 5. Annotation Validation

Structural validation performed across all dataset splits:

| Check | Issues |
|---|---:|
| Missing annotation files | 0 |
| Incorrect annotation format | 0 |
| Invalid class IDs | 0 |
| Invalid coordinates | 0 |
| Invalid box dimensions | 0 |

**Result:** No structural annotation issues detected.

## 6. Findings and Next Steps

**Identified risks:**
- Significant class imbalance, particularly No-helmet.
- Limited No-helmet representation in the validation set.
- Variation in original image resolutions.

**Decisions:**
- Retain the existing dataset and annotations.
- Preserve the existing train/validation/test splits.
- Use YOLO's built-in resizing and letterboxing during training rather than manually resizing original images.
- Investigate augmentation strategies to improve minority-class representation.

**Next Phase:** Preprocessing and Augmentation Experiments.

Two controlled experiments will be conducted:

1. Baseline training without augmentation.
2. Training with selected augmentation techniques.

Performance will be compared using overall and per-class evaluation metrics.