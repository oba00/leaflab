# Flowers 102 frozen-DINO recognizer: findings

These are development-selected validation results, not final-test confirmation. No automatic promotion or distillation follows.

Completed 16 October 2026 (Shanghai). All seven classifiers converged, the saved
results passed remote and separate local JSON audits, the unique output archive
is verified on the Mac, and instance **56122874 is Stopped/Exited**.

## Main finding

**Changing the pretrained representation produced a substantial recognition
improvement in this local comparison.** We replaced the constrained Compact
recognizer with a frozen, generic DINOv2 encoder and trained only a small linear
classifier. This is an actual trained recognition candidate, not an oracle,
crop-selection screen, ensemble or rearrangement of Compact's answers.

The selected frozen DINOv2-B/14 recognizer classified **1016/1,020 (99.61%)** correctly; macro recall **99.61%**.
Selected regularization: `1e-06`. Validation selected among seven train-only fitted heads.

## Paired comparison against every retained Compact seed

| Compact seed | Compact accuracy | DINO minus Compact (pp) | Corrected | Regressed | Net correct |
| --- | ---: | ---: | ---: | ---: | ---: |
| 17 | 86.57% | +13.04 | 134 | 1 | +133 |
| 29 | 88.43% | +11.18 | 114 | 0 | +114 |
| 43 | 86.37% | +13.24 | 135 | 0 | +135 |

Against the strongest retained Compact seed (29), the observed difference is **+11.18 percentage points**.
Compact seed 29 made 118 errors; DINO made four. On the exact same image IDs and
bytes, DINO corrected **114** errors and spoiled **none** of that baseline's
correct predictions. These are 1,020 unique validation photographs, not three
independent evaluation populations. Each seed comparison reuses the same photos.

Recall improved in **56 classes** versus seed 29 and was unchanged in the other
46. Against seeds 17 and 43, 63 classes improved and no class had lower net
recall. Seed 17 does have one individual regression, image 2350, which is not
hidden by its class-level net gain.

## What we did and how

1. Reused the official **1,020 training and 1,020 validation photographs**, the
   retained original Compact models, and the prepared package. All **6,149
   protected test images were excluded** from this run.
2. Loaded official generic DINOv2 ViT-B/14, froze all 86,580,480 encoder
   parameters, and extracted one 768-dimensional feature per photograph from
   a deterministic 448 × 448 view. There was no transformer fine-tuning.
3. Fitted seven L2-regularized, 102-class linear classifiers using **training
   labels only**. Validation selected regularization after fitting; it was
   not passed to the optimizer. All seven fits converged on their first attempt.
4. Compared the selected classifier with **every** retained original Compact
   seed, including strongest seed 29, and measured real same-host cost.
5. Reconstructed predictions from coefficients and features remotely; separately
   checked JSON arithmetic, all paired cases and timing percentiles locally.
   Backed up the outputs before Stop. No model or image ran on Mac.

The objective, selection rule, source identities and verification trail are in
[Methods](FLOWERS102_DINOV2_METHODS.md).

## All seven fitted settings

| Lambda | Validation accuracy | Macro recall | NLL | Brier | Optimizer attempts |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 1e-06 | 99.61% | 99.61% | 0.042855 | 0.008272 | 1 |
| 1e-05 | 99.51% | 99.51% | 0.038058 | 0.008411 | 1 |
| 0.0001 | 99.51% | 99.51% | 0.033799 | 0.008473 | 1 |
| 0.001 | 99.51% | 99.51% | 0.031923 | 0.008639 | 1 |
| 0.01 | 99.51% | 99.51% | 0.040803 | 0.009533 | 1 |
| 0.1 | 99.51% | 99.51% | 0.107080 | 0.018791 | 1 |
| 1 | 99.51% | 99.51% | 0.531173 | 0.171822 | 1 |

The selected setting got 1,016 correct; each other setting got 1,015. The large
advantage over Compact was therefore **not dependent on one isolated successful
regularization value** in this declared grid. This does not authorize extending
the grid or establish robustness outside it.

Selection prioritized correct classification, then negative log-likelihood
(NLL), then stronger regularization. The selected head did **not** have the
lowest NLL: lambda 0.001 did. We kept the declared rule. Lower NLL and Brier are
better probability scores, but these are not separately validated application
confidence percentages.

## Actual same-host batch-one measurements

| Recognizer | Forward p50 / p95 (ms) | Full pipeline p50 / p95 (ms) | Peak allocated GPU MiB | Load seconds |
| --- | ---: | ---: | ---: | ---: |
| compact-17 | 8.563 / 8.898 | 26.740 / 28.199 | 62.24 | 0.198 |
| compact-29 | 8.676 / 8.993 | 27.130 / 28.586 | 62.24 | 0.188 |
| compact-43 | 8.657 / 9.018 | 27.220 / 28.631 | 62.24 | 0.189 |
| dinov2 | 14.843 / 14.909 | 26.102 / 27.487 | 399.48 | 2.847 |

Full pipeline includes byte reading/hash checking, decode, preprocessing, host-to-device transfer and forward; model loading is separate. No speed inference is made from view counts.

These are 100 fixed training photographs, batch one, after ten warm-ups on the
same RTX 4090. DINO's median forward pass was **1.71× slower** than Compact seed
29 and used **6.42×** its peak allocated memory. Single-view preprocessing
offset that disadvantage in this implementation's full-pipeline measurement.
The roughly 1 ms full-pipeline difference is not a repeated benchmark or a claim
that DINO is universally faster. Cold loading was substantially slower too.
Upload, network, UI and service concurrency are not included.

Feature extraction processed all 2,040 photographs in **49.33 seconds**
(about 41.35 images/second), at batch 16 with **zero OOM reductions**. Peak
allocated memory during extraction was 928.82 MiB. The seven head-fitting stages
totalled about 10.59 seconds. The worker recorded 76.78 seconds through its
summary; provisioning, independent final audit and backup are separate. There
was no native retry or need for a long neural-network training run.

## The four remaining mistakes

Labels below are preserved **zero-based class indices**, not guessed flower
names. No visual or label adjudication was performed in this reporting stage.

| Image ID | Reference class | Predicted class |
| ---: | ---: | ---: |
| 2350 | 42 | 90 |
| 6519 | 25 | 44 |
| 6894 | 30 | 29 |
| 7674 | 95 | 96 |

98 classes had 10/10 correct; classes 25, 30, 42 and 95 each had 9/10. With ten
validation photographs per class, recalls are coarse observations, not precise
population guarantees. Accuracy equals macro recall because support is equal.

## Per-class recognition

| Class index | Correct / support | Recall |
| ---: | ---: | ---: |
| 0 | 10 / 10 | 100.00% |
| 1 | 10 / 10 | 100.00% |
| 2 | 10 / 10 | 100.00% |
| 3 | 10 / 10 | 100.00% |
| 4 | 10 / 10 | 100.00% |
| 5 | 10 / 10 | 100.00% |
| 6 | 10 / 10 | 100.00% |
| 7 | 10 / 10 | 100.00% |
| 8 | 10 / 10 | 100.00% |
| 9 | 10 / 10 | 100.00% |
| 10 | 10 / 10 | 100.00% |
| 11 | 10 / 10 | 100.00% |
| 12 | 10 / 10 | 100.00% |
| 13 | 10 / 10 | 100.00% |
| 14 | 10 / 10 | 100.00% |
| 15 | 10 / 10 | 100.00% |
| 16 | 10 / 10 | 100.00% |
| 17 | 10 / 10 | 100.00% |
| 18 | 10 / 10 | 100.00% |
| 19 | 10 / 10 | 100.00% |
| 20 | 10 / 10 | 100.00% |
| 21 | 10 / 10 | 100.00% |
| 22 | 10 / 10 | 100.00% |
| 23 | 10 / 10 | 100.00% |
| 24 | 10 / 10 | 100.00% |
| 25 | 9 / 10 | 90.00% |
| 26 | 10 / 10 | 100.00% |
| 27 | 10 / 10 | 100.00% |
| 28 | 10 / 10 | 100.00% |
| 29 | 10 / 10 | 100.00% |
| 30 | 9 / 10 | 90.00% |
| 31 | 10 / 10 | 100.00% |
| 32 | 10 / 10 | 100.00% |
| 33 | 10 / 10 | 100.00% |
| 34 | 10 / 10 | 100.00% |
| 35 | 10 / 10 | 100.00% |
| 36 | 10 / 10 | 100.00% |
| 37 | 10 / 10 | 100.00% |
| 38 | 10 / 10 | 100.00% |
| 39 | 10 / 10 | 100.00% |
| 40 | 10 / 10 | 100.00% |
| 41 | 10 / 10 | 100.00% |
| 42 | 9 / 10 | 90.00% |
| 43 | 10 / 10 | 100.00% |
| 44 | 10 / 10 | 100.00% |
| 45 | 10 / 10 | 100.00% |
| 46 | 10 / 10 | 100.00% |
| 47 | 10 / 10 | 100.00% |
| 48 | 10 / 10 | 100.00% |
| 49 | 10 / 10 | 100.00% |
| 50 | 10 / 10 | 100.00% |
| 51 | 10 / 10 | 100.00% |
| 52 | 10 / 10 | 100.00% |
| 53 | 10 / 10 | 100.00% |
| 54 | 10 / 10 | 100.00% |
| 55 | 10 / 10 | 100.00% |
| 56 | 10 / 10 | 100.00% |
| 57 | 10 / 10 | 100.00% |
| 58 | 10 / 10 | 100.00% |
| 59 | 10 / 10 | 100.00% |
| 60 | 10 / 10 | 100.00% |
| 61 | 10 / 10 | 100.00% |
| 62 | 10 / 10 | 100.00% |
| 63 | 10 / 10 | 100.00% |
| 64 | 10 / 10 | 100.00% |
| 65 | 10 / 10 | 100.00% |
| 66 | 10 / 10 | 100.00% |
| 67 | 10 / 10 | 100.00% |
| 68 | 10 / 10 | 100.00% |
| 69 | 10 / 10 | 100.00% |
| 70 | 10 / 10 | 100.00% |
| 71 | 10 / 10 | 100.00% |
| 72 | 10 / 10 | 100.00% |
| 73 | 10 / 10 | 100.00% |
| 74 | 10 / 10 | 100.00% |
| 75 | 10 / 10 | 100.00% |
| 76 | 10 / 10 | 100.00% |
| 77 | 10 / 10 | 100.00% |
| 78 | 10 / 10 | 100.00% |
| 79 | 10 / 10 | 100.00% |
| 80 | 10 / 10 | 100.00% |
| 81 | 10 / 10 | 100.00% |
| 82 | 10 / 10 | 100.00% |
| 83 | 10 / 10 | 100.00% |
| 84 | 10 / 10 | 100.00% |
| 85 | 10 / 10 | 100.00% |
| 86 | 10 / 10 | 100.00% |
| 87 | 10 / 10 | 100.00% |
| 88 | 10 / 10 | 100.00% |
| 89 | 10 / 10 | 100.00% |
| 90 | 10 / 10 | 100.00% |
| 91 | 10 / 10 | 100.00% |
| 92 | 10 / 10 | 100.00% |
| 93 | 10 / 10 | 100.00% |
| 94 | 10 / 10 | 100.00% |
| 95 | 9 / 10 | 90.00% |
| 96 | 10 / 10 | 100.00% |
| 97 | 10 / 10 | 100.00% |
| 98 | 10 / 10 | 100.00% |
| 99 | 10 / 10 | 100.00% |
| 100 | 10 / 10 | 100.00% |
| 101 | 10 / 10 | 100.00% |

## Limits and conclusion

**The representation-first direction now has strong local evidence.** Unlike
the negative coverage and fusion interventions, this candidate beats the
strongest retained Compact baseline by a large margin on the same exposed
validation population, with no regressions against that strongest seed.

This establishes a stronger **development recognizer** and credible candidate
teacher. It does not establish a novel contribution, independent test result,
student-transfer benefit or deployment readiness. Ordinary distillation remains
an established baseline for any separately approved next study; a custom
view-conditioned transfer component must beat it, not just older weak variants.

Important limits remain:

- Compact selected checkpoints over 20 epochs per seed; DINO selected seven
  head settings. Architecture, pretraining scale and input processing differ.
  This is a practical system comparison, not an isolated architecture effect or
  a claim to have exhausted competent Compact training recipes.
- The validation photographs were exposed in previous development and selected
  this head. They are **not independent final confirmation**. No test inference,
  test-driven tuning or train-plus-validation refit occurred here.
- Historical intake found no exact train–validation duplicates, but flagged one
  unadjudicated perceptual-hash train–validation candidate. Exact duplicates
  involving protected test and unknown physical-subject overlap remain relevant
  to a future frozen test policy. Methods preserves the exact record.
- DINOv2 pretraining curation used Flowers training images as a retrieval
  source. Broad pretraining is not equivalent to learning a visual representation
  from only these 1,020 labeled photographs. Its published transfer result uses
  a different protocol and is not a matched replication claim.
  [DINOv2 paper](https://arxiv.org/pdf/2304.07193).
- One deterministic fitting pipeline was run, not three artificial DINO seed
  replications. No independent-person or institutional approval is claimed.

The tomato demo, original Compact checkpoints and previous negative studies
are unchanged. No automatic promotion or follow-on GPU study was started.

## Evidence and completed handoff

- [Audited summary and paired case IDs](../../outputs/preservation/flowers102_dinov2_56122874_20261016/retained/run1/run/summary.json)
- [All 1,020 predictions](../../outputs/preservation/flowers102_dinov2_56122874_20261016/retained/run1/run/validation-predictions.json)
- [Remote native audit](../../outputs/preservation/flowers102_dinov2_56122874_20261016/retained/run1/run/audit.json)
- [Separate local JSON reconciliation](../../outputs/flowers102/dinov2_56122874_20261016/report-json-readback.json)
- [All timing observations](../../outputs/preservation/flowers102_dinov2_56122874_20261016/retained/run1/run/timing.json)
- [Mac member-by-member backup receipt](../../outputs/preservation/flowers102_dinov2_56122874_20261016/mac-readback.json)
- [Independent Stop observation](../../outputs/preservation/flowers102_dinov2_56122874_20261016/provider-stop.json)

The archive contains 213 unique output/source/log payload files, 35,947,250 raw
bytes, compressed to 23,645,466 bytes. Separate receipts and reports are local
too. Public model/data inputs were already retained and not downloaded again.
Compute stopped before report writing.

Rubric relevance: stronger baseline development, implementation, reproducible
evaluation, critical interpretation and attribution. Main performed source and
result self-review; separate arithmetic is not independent human review. This
handoff adds the findings, methods and JSON-check receipts and updates project
records. Next handoff is human review before a separate student-transfer study,
not an automatically released experiment or a finished-FYP claim.
