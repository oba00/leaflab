# Flowers 102 ordinary distillation — ready for a separately authorized GPU run

16 October 2026, Shanghai. Main Supervisor; source-only preparation approved by
the Initiator. **The package is prepared and source-tested. No student experiment
has run, no new accuracy is known, and the GPU remains off.** Existing instance
56122874 was independently verified Stopped at the preceding milestone; it has
not been contacted, started or otherwise operated during this preparation.

## What we will test

Can the demonstrated DINO recognizer improve Compact through ordinary output
distillation, without adding a teacher or changing the student at deployment?

The retained DINO result is 1016/1020 exposed-validation photographs correct
(99.6078%), versus the strongest retained Compact seed's 902/1020 (88.4314%).
That is motivation for a teacher, **not a forecast of student performance**.
See the completed [DINO findings](FLOWERS102_DINOV2_FINDINGS.md) and
[methods](FLOWERS102_DINOV2_METHODS.md). They remain unchanged.

| Condition | Temperature | KD weight alpha | Seeds | Fits |
|---|---:|---:|---|---:|
| Matched supervised Compact | Not applicable | 0 | 17, 29, 43 | 3 |
| Ordinary KD | 2 | 0.25 | 17, 29, 43 | 3 |
| Ordinary KD | 2 | 0.50 | 17, 29, 43 | 3 |
| Ordinary KD | 4 | 0.25 | 17, 29, 43 | 3 |
| Ordinary KD | 4 | 0.50 | 17, 29, 43 | 3 |

All 15 fits start fresh from the same ImageNet initializer and identical heads
within each seed. They use the same 1020 official training images, deterministic
whole-photo/nine-detail views, 224-pixel view size, batch12, 20 epochs, 1700
optimizer updates, AdamW, partial encoder training and frozen BatchNorm statistics.
The head/encoder learning rates stay 0.001/0.0001; weight decay stays 0.0001.
The primary comparison is **new KD versus new matched supervised controls**,
not extra training versus a weaker historical checkpoint.

The existing 1020 official validation images select epochs and the shared KD
setting. All 6149 protected test images remain excluded. No image acquisition,
new training images, random augmentation or per-crop teacher supervision is added.

## Exactly how the loss works

Compact's deployed prediction remains the arithmetic mean of overview and detail
softmax probabilities. It is not replaced by the softmax of mean logits.

- Hard-label supervision: `L_sup = 0.5 * (CE_overview + CE_detail)` in both arms.
- Student distribution at temperature T: `softmax(log(p_final) / T)`.
- Teacher distribution: `softmax(retained_teacher_logits / T)`.
- Distillation term: `T² * KL(teacher_T || student_T)`.
- Combined loss: `(1-alpha) * L_sup + alpha * distillation_term`.

The student mixture is computed with log-softmax/logaddexp, so very small
probabilities do not need an arbitrary clipping floor. Teacher targets are
detached, finite and joined by exact training image IDs. The real labels remain
in every update. Alpha is the convex mixture coefficient, not an unscaled extra
loss multiplier.

This is established knowledge distillation, credited to
[Hinton, Vinyals and Dean](https://arxiv.org/abs/1503.02531). It is not the proposed
custom view-conditioned contribution. The teacher sees its fixed 448-pixel
center crop; Compact sees its original ten views. This is whole-image output
transfer, not a claim of identical teacher/student pixels or view-matched KD.

## Reuse and leakage safeguards

The kit reuses the selected DINO lambda1e-6 linear head and 64 already retained
feature shards. **It contains no DINO encoder weights and does not reload or
retrain DINO.** The future remote worker reconstructs the train-only logits once
and checks the linear-map calculation with separate NumPy/Torch float64 arithmetic.

The archived boundary shard contains 12 training and four validation rows. This
is disclosed, not relabeled as train-only storage: those four rows are discarded
before classifier arithmetic. No validation targets enter the lookup table.
The training loop refuses any ID outside the exact 1020-image training population.
The selected-head archive contains coefficients only, not validation probabilities.

All actual feature/model arrays remained opaque storage bytes on this Mac.
Local execution used generated fixtures, code, JSON and byte hashing/copying only.
Remote array reconstruction and CUDA compatibility are still future checks.

## Selection, reporting and interpretation

Each fit selects maximum validation accuracy, with the earliest epoch winning a
tie. Select **one shared KD setting** by total correct predictions over all three
seeds; ties prefer lower alpha, then lower temperature. Never select a different
KD setting per seed or replace failed seeds. All 15 fit outcomes and all four
paired KD-minus-supervised comparisons remain reported.

The audit reports accuracy, macro recall, all 102 class outcomes, paired corrections
and regressions, matched initialization/batch-order evidence and selected epochs.
Batch-one latency and allocated memory are measured on the same future host for
each selected supervised/KD seed. Training elapsed time and peak GPU allocation
are also retained. The student has the same 1,114,194 total / 953,474 trainable
parameters and no teacher dependency at inference. Equal architecture is not a
substitute for actual timing; no new DINO-versus-student speed claim is inferred.

Important limitations:

- Four KD settings versus one supervised recipe means unequal family-level
  selection opportunities, even with matched per-fit training and epoch selection.
- The teacher and new student settings use the same exposed validation set.
  A selected improvement is development evidence, not independent confirmation.
- The fixed recipe is a controlled first comparison, not proof of optimal Compact
  training or optimal distillation. It does not test longer training or augmentation.
- Prior duplicate/pretraining-exposure disclosures remain. DINO's much broader
  pretraining and Flowers training-split retrieval source must still be credited.
- An accuracy gain, an efficiency trade-off and algorithmic novelty are separate
  claims. No gain, automatic promotion, grade or finished-FYP outcome is promised.

## Verification completed

**54 generated/affected tests passed in 25.21 seconds**, including 42 new tests
and 12 affected Compact model/engine regressions. Explicit failing tests preceded
the loss, target-loader, workflow/package and strengthened checkpoint checks.

Checks cover stable probability-mixture KD and T² scaling, teacher detachment,
extreme logits, train-only joins, invalid settings, exact finite queue/fail-stop
behavior, all-seed shared selection, generated full 15-result audit, corruption
rejection, output/metric reconciliation, changed initialization/order detection,
frozen weights/BatchNorm retention, optimizer step coverage, absolute timeout,
inactive/expired/wrong-host authority and byte-only custody. The generated report
contains every setting and the development limitations.

The sealed source imports and verifies from its own package directory. Every
directory and archive payload has its size and SHA checked. These are engineering
readiness checks, not actual student training or a native performance result.

The handoff is **package-v2**. A pre-release guide sentence was clarified to say
that teacher **encoder** weights are absent (the selected linear head is present).
All executable code is byte-identical to the tested v1 draft. Five focused package
checks passed again in0.20seconds; v1 is retained as draft history, not for release.

## Ready files and byte identities

- [Portable kit — about 100 MB](../../outputs/flowers102/distillation_20261016/ordinary-distillation-kit-v2.tar.gz)
- [Exact run guide](../../outputs/flowers102/distillation_20261016/package-v2/code/experiments/flowers102_distill/RUN_GUIDE.md)
- [Verification receipt](../../outputs/flowers102/distillation_20261016/preparation-readback.json)
- [Approved implementation plan](../../outputs/flowers102/distillation_20261016/implementation-plan.md)

Package directory: 2129 inventoried payloads / 102,837,857 raw bytes.
Archive: 2130 payloads including package inventory, plus custody inventory =
2131 regular members / 103,193,237 raw payload bytes. Compressed size:
**100,101,751 bytes**. Archive SHA256:

`8177057f084a05f35952cfc5b972fa071c16173d112acf007276abbb4719915d`

Package inventory SHA256:

`85a9c1effb5fade3d011ebda2b760392d8f7185da79a421fbb73b7df988ad334`

Selected teacher-head SHA256:

`c979e1ee70ff87a0a2670ce05d5e1a19e41758c3a144adc84818f3fe4e4411ec`

## What remains before and after launch

Only fresh run-specific authority, actual host identity and pinned CUDA-runtime
admission remain before launch. An available RTX4090 24GB / 50GB-storage instance
is the intended resource class; actual throughput/memory will be measured early.
No earlier deadline or spending window is renewed by this source preparation.

The launcher refuses inactive authority, wrong package/host/clock, existing output
directories and missing external timeout. A failure is preserved without automatic
native retry. Full completion requires the actual 15 fits, native target/checkpoint
audit, clean exit and owned-process absence. Then preserve unique outputs/source/
controls/failures, verify every off-instance count/size/hash, notify custody and
Stop the exact authorized instance once. Do not keep it running for local writing.

Tomato demo, original Compact, DINO reference, all previous positive/negative
studies and protected-test boundaries remain unchanged. No Git push or deployment.

## Project handoff

Affected rubric: implementation depth, controlled comparisons, reproducibility,
critical interpretation and academic attribution. Files added: isolated distillation
module/tests, sealed input/source package, run guide, implementation plan and this
readiness/checkpoint record; compact project/decision/contribution/weekly indexes
are updated without erasing history. Existing modules/results are reused unchanged.
Main performed the combined source/self-review; no independent-person approval is
claimed and registered A/B/C owners remain on hold. Next handoff is the Initiator's
GPU-run decision, not another data search or custom-method study.
