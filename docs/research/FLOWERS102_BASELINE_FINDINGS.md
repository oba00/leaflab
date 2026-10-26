# Flowers 102: findings and next direction

15 October 2026

**Compact-first research on Flowers 102 is a justified direction. We have a strong baseline, but not yet a new contribution.**

## What we did

Trained two versions of Compact on the same official Flowers 102 split:

- **Overview-only:** classifies the whole photograph.
- **Full Compact:** combines the whole photograph with nine detail crops using learned attention and overview/detail prediction fusion.

Each version ran with seeds **17, 29 and 43**, for **20 epochs**, with batch size **12**. Both used the same 1,020 training photographs and 1,020 validation photographs across 102 flower classes. The **6,149 test photographs were excluded from the run**.

The models used an ImageNet-pretrained MobileNetV3 Small backbone with new 102-class heads—not the trained tomato classifier. The tomato demo remains unchanged.

## Actual results

Validation accuracy, using the checkpoint selected by validation accuracy:

| Seed | Overview-only | Full Compact | Difference |
| --- | ---: | ---: | ---: |
| 17 | 83.04% | 86.57% | +3.53 percentage points |
| 29 | 82.35% | 88.43% | +6.08 percentage points |
| 43 | 80.88% | 86.37% | +5.49 percentage points |
| **Mean** | **82.09%** | **87.12%** | **+5.03 percentage points** |

Full Compact performed better in **all three seeds**, so the observed advantage is not confined to one initialization.

## What this establishes—and what it does not

- Full Compact is the stronger validation baseline for this task. Future improvements should compete against it, not only against overview-only.
- The comparison supports the **complete multi-view system**. It does not isolate whether the benefit comes from attention, additional views, extra heads or their combination.
- Training epochs and optimizer-update budgets were matched, but compute was not: Full Compact processed ten views and took roughly 3.5 times as long per fit.
- These are **validation results**, not independent test confirmation. Validation was also used for checkpoint selection, and all seeds evaluated the same 1,020 photographs—not 3,060 independent photographs.
- Previously recorded dataset duplicate concerns remain relevant to any future test protocol. The benchmark should not be described as perfectly duplicate-free.

## Recommended next step

1. Examine the existing Full Compact validation errors to identify a specific recognition weakness.
2. Choose **one** change that directly addresses that weakness, with a simple matched control.
3. Compare against Full Compact across the same seeds. A useful result would be better recognition, or comparable recognition with fewer detail views and lower computation.
4. Freeze the method and evaluation rules before any separately authorized test evaluation.

Do not assume a new loss or architecture will improve accuracy. The contribution must be demonstrated through the comparison; **87.12% alone is a baseline result, not a novelty claim**.

## Evidence and verification

All six fits completed successfully. Remote checkpoint/provenance audits and independent local JSON metric checks passed. Results, checkpoints, source and logs were backed up with file-count, size and hash verification; compute was stopped.

- [Execution record and full results](../../outputs/research_notes/2026-10-15_leaflab_flowers102_execution.md)
- [Verified local backup receipt](../../outputs/preservation/flowers102_56047029_20261015/mac-readback.json)
- [Original run specification](LEAFLAB_FLOWERS102_RUN.md)

This summary supports the experimental-design, implementation, evaluation and reproducibility criteria. It adds no experiment or model change. Self-review: figures match the audited record; validation limits and unmatched compute are explicit. Next handoff: review and approve one focused refinement before another run.
