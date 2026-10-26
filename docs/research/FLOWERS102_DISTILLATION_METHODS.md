# Flowers 102 ordinary DINO-to-Compact distillation — methods and reproducibility

16 October 2026 · Main Supervisor · Task `leaflab_flowers102_ordinary_distillation_v1`.

The fixed 15-fit comparison is complete. Its [findings](FLOWERS102_DISTILLATION_FINDINGS.md) report a selected mean validation gain of 1.6667 percentage points. This document explains exactly what ran, what was held fixed, how the results were checked and what was preserved. No protected-test conclusion or novel-method claim is made.

## 1. Question and experimental boundary

**Can an already stronger DINO recognizer improve the original small Compact model through ordinary output distillation, while leaving student deployment unchanged?**

The prior frozen DINOv2-B/14 plus linear classifier produced 1,016/1,020 correct validation predictions. That established a useful teacher candidate; it did not imply that a small student would attain the same result. This study tested ordinary knowledge distillation before any custom cross-view mechanism.

The intervention is the training objective. We did not alter Compact’s architecture, crop geometry, supervised labels, inference fusion, training population or training length. We did not load or retrain the DINO image encoder, run a crop-search diagnostic, add a fusion gate, train on validation labels, open test outcomes or change the tomato demo. All earlier failed experiments and original results remain retained.

## 2. Conditions, matching and selection

| Condition identifier | Temperature T | KD coefficient α | Seeds | Fresh fits |
|---|---:|---:|---|---:|
| `supervised` | Not used | 0 | 17, 29, 43 | 3 |
| `kd_t2_a025` | 2 | 0.25 | 17, 29, 43 | 3 |
| `kd_t2_a050` | 2 | 0.50 | 17, 29, 43 | 3 |
| `kd_t4_a025` | 4 | 0.25 | 17, 29, 43 | 3 |
| `kd_t4_a050` | 4 | 0.50 | 17, 29, 43 | 3 |

Every condition starts fresh from the same pinned ImageNet initializer and new 102-class heads. Within a seed, the full initial state digest and all 20 training-order digests must agree across conditions. The audit checks this rather than assuming that a matching seed argument is sufficient. No old trained Compact checkpoint is continued, no partial optimizer state is stitched in, and no failed seed is replaced.

Every fit completes 20 epochs. The selected checkpoint is the epoch with highest validation accuracy; an exact tie keeps the earlier checkpoint. After all 15 fits finish, a **single shared KD setting** is selected by the sum of correct predictions over the three seeds. Ties prefer lower α and then lower T. There is no per-seed setting selection or ensemble. The observed winner, T=4 / α=0.25, has a unique highest total.

This matches the per-fit optimization and checkpoint-selection budgets, but not the family-level hyperparameter budgets: four KD settings compete against one supervised recipe. That asymmetry is disclosed alongside every outcome, not hidden by reporting only the winner.

## 3. Dataset, labels and exposure

We reused the official [Oxford Flowers 102](https://www.robots.ox.ac.uk/~vgg/data/flowers/102/) data and split metadata. The execution package contains:

| Population | Images | Per class | Role in this study |
|---|---:|---:|---|
| Official training | 1,020 | 10 | Supervised updates and teacher targets |
| Official validation | 1,020 | 10 | Epoch selection, shared-setting selection and development reporting |
| Official test | 6,149 | Unequal | Excluded from package and execution |

Class indices remain the fixed zero-based labels 0–101. Image IDs, labels, split roles, byte sizes and SHA256 hashes are bound in the admitted train/validation manifest. There is no new image acquisition, relabeling, split reshuffle, train+validation refit or extra unlabeled teacher-training pool.

The earlier CPU intake decoded all 8,189 source images before these experiments. It found no exact train–validation duplicates, but recorded four same-class exact pairs: train 7307/test 7309, validation 8077/test 8067, test 7323/test 7328, and test 7885/test 7886. Perceptual hashing flagged 22 candidate pairs, including one train–validation candidate; these were not adjudicated as confirmed duplicates. Physical-subject independence is unknown. These are historical preparation findings, not fresh test inspection in this run. See [earlier preparation](../../outputs/research_notes/2026-10-15_leaflab_flowers102_preparation.md).

The validation population has already informed multiple development decisions, including teacher selection. It is not independent final confirmation. A future final-test protocol must fix its overlap/sensitivity policy before examining test outcomes; this run does not authorize that release.

## 4. The unchanged student and its image inputs

The student is the original Flowers Compact port, not a tomato checkpoint:

- ImageNet-pretrained MobileNetV3 Small feature encoder, followed by global average pooling to a 576-dimensional feature per view.
- An overview head: 576→128, SiLU, then 128→102.
- For the detail branch: 576→128 with SiLU, a 102-class classifier and a separate 102-class attention scorer. Attention is normalized across the nine detail views for each class; it weights the corresponding crop-class logits.
- Final probabilities are the arithmetic average of the overview and detail softmax distributions.

Each photo is EXIF-oriented and converted to RGB. Its ten deterministic inputs are the full photo plus nine half-width/half-height boxes at normalized upper-left coordinates from `{0, 0.25, 0.5} × {0, 0.25, 0.5}`. Crop boundaries use floor for the upper-left and ceil for the lower-right. Every view is resized directly to 224×224 with bilinear interpolation, converted to float32 in [0,1], and ImageNet-normalized with mean `(0.485, 0.456, 0.406)` and standard deviation `(0.229, 0.224, 0.225)`.

This student resizing is not claimed to preserve aspect ratio; the same original preprocessing is used in every arm. There is no stochastic augmentation. The shared encoder’s feature blocks indexed 8 onward are trainable; earlier blocks remain frozen. All BatchNorm running statistics remain frozen. The final model has **1,114,194 total parameters / 953,474 trainable parameters** in every condition.

## 5. Teacher targets without rerunning the teacher encoder

The teacher is the previously selected generic DINOv2 ViT-B/14 frozen-feature recognizer with the retained λ=10⁻⁶ linear head. Its earlier input was one fixed 448-pixel center-cropped view; its representation and classifier provenance remain in the [DINO methods](FLOWERS102_DINOV2_METHODS.md). DINOv2 is credited to [Oquab et al.](https://arxiv.org/abs/2304.07193).

The new package reuses the retained 768-dimensional feature shards and linear-head coefficients. It contains **no teacher image-encoder weights**. On remote Linux, we reconstruct training logits as:

\[
z_t(x) = f_t(x)W^\mathsf{T} + b.
\]

The existing features and head are fixed. No teacher parameter is updated. Separate NumPy and PyTorch float64 calculations agree with declared relative/absolute tolerances of 10⁻¹⁰. The saved target table contains exactly **1,020 training IDs × 102 class scores**. The training lookup uses float32 scores, detached from the student gradient.

One retained boundary shard contains 12 training feature rows and four validation feature rows. This is explicitly acknowledged as storage collateral. The four validation rows are discarded **before classifier arithmetic**; they never become targets or an unlabeled training pool. Strict ID/label/split/hash joins and lookup checks reject non-training or duplicate target requests. The audit reconstructs and compares the saved training targets again on the remote host.

Teacher-head selection itself used this exposed validation population in the earlier study. Excluding validation targets from gradient updates does not erase that model-selection exposure.

## 6. Exact loss and numerical implementation

Let `a` and `b` be the overview and detail logits, `y` the true training label, and `z_t` the fixed teacher logits. The original deployed student probabilities remain:

\[
p_s = \tfrac12\bigl[\operatorname{softmax}(a)+\operatorname{softmax}(b)\bigr].
\]

Hard-label supervision is retained for both branches:

\[
\mathcal L_{sup} = \tfrac12\bigl[\operatorname{CE}(a,y)+\operatorname{CE}(b,y)\bigr].
\]

The softened teacher and student distributions are:

\[
q_T = \operatorname{softmax}(z_t/T),\qquad
p_{s,T} = \operatorname{softmax}(\log p_s/T).
\]

The training loss for a KD condition is:

\[
\mathcal L = (1-\alpha)\mathcal L_{sup}
 + \alpha T^2\operatorname{KL}(q_T\,\|\,p_{s,T}).
\]

For supervised, α=0 and only the original supervised loss is used. α is a convex mixing coefficient; it reduces the hard-label term as the distillation term is added. The comparison therefore tests this complete ordinary-KD recipe, not an isolated change with identical hard-label weight.

Implementation details that matter:

1. `log(p_s)` is computed with `logaddexp(log_softmax(a), log_softmax(b)) − log(2)`. It is **not** the log-softmax of averaged branch logits, and does not require clipping probabilities to an arbitrary floor.
2. KL uses teacher-to-student direction, batch-mean reduction and explicit T² scaling.
3. Teacher targets are detached; no gradient or optimizer parameter belongs to the teacher.
4. Training loss, logits and gradients must be finite. The audit reconciles epoch-average total loss against its weighted components.
5. Deployment uses the ordinary untempered `p_s`, with no teacher and no extra inference loss or gate.

This is an implementation of established temperature-scaled output distillation, attributed to [Hinton, Vinyals and Dean (2015)](https://arxiv.org/abs/1503.02531). It is not a new algorithm. The teacher’s center crop and student’s ten views differ; this is not same-view or per-crop distillation and does not test the proposed view-conditioned transfer mechanism.

## 7. Training and runtime

| Item | Fixed value |
|---|---|
| Epochs / batch size | 20 / 12 |
| Training batches per epoch | 85, no partial batch |
| Updates / image presentations per fit | 1,700 / 20,400 |
| Optimizer | AdamW |
| Head / trainable encoder learning rates | 0.001 / 0.0001 |
| Weight decay | 0.0001 |
| Precision | Float32; TF32 disabled for matrix multiplication and cuDNN |
| Determinism controls | Deterministic PyTorch algorithms enabled; cuDNN benchmark disabled |
| Loader | Four workers, pinned memory, persistent workers, seed-specific generators |
| CPU compute threads | Two |
| Validation | Every epoch, same fixed views, no gradients |
| Training augmentation | None beyond fixed views and normalization |

All fits ran on the same exact RTX 4090 instance. Runtime was Python **3.11.16**, PyTorch **2.11.0+cu126**, torchvision **0.26.0+cu126**, NumPy **1.26.4**, SciPy **1.17.1**, Pillow **12.2.0**, driver **595.104.02**. The model loop used CUDA, with no local-Mac or CPU-model fallback.

| Condition | Fit seconds, seed 17 / 29 / 43 | Mean seconds | Peak allocated training memory (bytes) |
|---|---|---:|---:|
| Supervised | 271.227 / 287.026 / 285.170 | 281.141 | 631,360,512 |
| T2 / α0.25 | 285.484 / 293.298 / 288.584 | 289.122 | 631,366,144 |
| T2 / α0.50 | 291.006 / 291.124 / 291.283 | 291.138 | 631,366,144 |
| T4 / α0.25 | 285.399 / 291.561 / 282.548 | 286.502 | 631,366,144 |
| T4 / α0.50 | 287.198 / 283.871 / 280.749 | 283.939 | 631,366,144 |

Fit timers include model setup, training, per-epoch validation and checkpoint writes. Summed fit time is **4,295.526 seconds**. Sequential condition order is supervised, T2/.25, T2/.50, T4/.25, T4/.50 within seeds 17, then 29, then 43. This was not a randomized hardware benchmark; differences of a few seconds must not be treated as isolated loss-computation effects.

Independent operating-system timeouts retained the original absolute deadline. The provider start was **00:02:44.286 UTC**, release **00:12:25.897 UTC**, and clean supervisor exit **01:24:52.656 UTC** on 16 October. Research and Stop ceilings were fixed at 03:42:44 and 04:02:44 UTC; neither was reset. The run completed early, so no extension was used.

## 8. Inference measurement

For each seed, the selected supervised and selected shared-KD checkpoints were loaded and measured on the same host. The first 100 training images sorted by image ID were used, after ten warm-up observations. Batch size was one and CUDA synchronization bracketed measurements.

Two times are retained for every observation: model forward alone; and decode/hash/preprocess/transfer/forward. The model-loading duration is recorded separately. Median and 95th percentile are interpolated from the 100 observations and independently recalculated by the audit. Peak CUDA allocated memory is recorded, not total context/driver memory.

All six measurements use identical student architecture and image IDs. Forward medians are approximately 7.05–7.08 ms; allocated inference memory is **98,816,000 bytes** in every measurement. The [findings](FLOWERS102_DISTILLATION_FINDINGS.md#5-what-happened-to-speed-and-model-size) show every median/p95. These sequential measurements support unchanged deployment structure, not a claim of lower latency, guaranteed application response time or a fresh DINO-versus-student benchmark.

## 9. Metrics and paired analysis

Accuracy is correct predictions divided by 1,020. Class recall is correct predictions for a class divided by its ten validation photographs. Macro recall averages the 102 recalls; here it equals accuracy except for floating-point summation noise.

We report each seed and condition, three-seed arithmetic means, descriptive sample standard deviations, and every KD-minus-supervised paired difference in percentage points. Pairing is by exact image ID and seed. Corrections and regressions are independently counted from saved labels and predictions; their difference must reconcile to the net correct-count change.

The [class appendix](FLOWERS102_DISTILLATION_CLASSES.md) contains all 102 classes and all 15 condition/seed counts. The native audit retains all four KD settings’ per-seed class changes and exact correction/regression IDs. The independent JSON analysis reproduces all confusion matrices and paired results without invoking the training code’s metric functions.

The 15,300 prediction records are not 15,300 distinct images. The independent validation population is only 1,020 photo IDs, with repeated conditions and seeds. No claim of statistical significance, confidence interval for future data, label-adjudicated error cause or causal per-class mechanism is made.

## 10. Verification actually completed

### Before release

The preparation record reports **54 generated/affected tests passing**: 42 new tests and 12 affected Compact regressions. The sealed package-v2 guide clarification also passed five focused package checks. These established source readiness, not real accuracy. They were not replayed during healthy execution.

The host/runtime and every staged package payload were verified before one native release. Exact source location, manifest, initializer, teacher head, feature journal, runtime versions, authority and GPU identity are checked by the worker. The immutable package-v2 contains 2,129 inventoried files; its portable archive has 2,130 payload files including package inventory, plus the custody inventory. No test images or DINO encoder weights are present.

### Native completion audit

The actual remote audit verified:

- All 15 unique conditions/seeds, 20 epochs, 1,700 updates and 20,400 training presentations per fit.
- The exact validation ID/label population, finite branch scores, final probability mixture, selected predictions, metrics, histories and selection rules.
- Both selected and last checkpoint keys, shapes, dtypes, finite values, recipe/seed/source binding and initial-state provenance.
- Frozen encoder parameters and BatchNorm buffers unchanged from the pinned initialization.
- Last checkpoints’ optimizer parameter coverage, learning rates, weight decay, Adam step 1,700, moments, CPU/CUDA/loader RNG state and history.
- Matched initial weights and epoch training order across conditions within each seed.
- The 1,020 train-only teacher targets reconstructed from the retained head/features, with no teacher encoder loaded.
- All six inference measurement records and recomputed percentiles.

`run/exit.json` records 15 complete fits. `supervisor-exit.json` records exit code zero and completed waiting. `completion.json` records `audited_preserve_before_stop`; no failure receipt exists. Fresh process inspection found the owned outer supervisor/launcher/worker-timeout/worker PIDs **1755 / 1756 / 1760 / 1761 absent** before preservation and again before Stop.

### Independent Mac custody and JSON readback

One preservation operation archived all unique closed run files and operator records. The Mac verification checked the compressed archive against the server’s complete receipt, checked every member’s size/SHA and safe regular-file paths, extracted to a new storage directory, and checked every extracted payload again.

The package’s JSON-only audit reproduced the native comparisons and paired outcomes. An additional **standard-library-only** calculation independently joined all 15 prediction files to the manifest, rebuilt all 15 confusion matrices, recomputed accuracy/macro recall, and reconciled all 12 paired comparisons and class changes. This processed JSON, not images, features or checkpoint tensors. Exact saved tensors and feature arrays remained opaque bytes on the Mac.

This is independently implemented arithmetic and destination readback, not a claim that a separate person or persistent project reviewer approved the result. Main remained the sole owner, with A/B/C on hold.

## 11. Preservation inventory and exact Stop

Local destination:

`outputs/preservation/flowers102_distillation_56172914_20261016/`

| Artifact scope | Verified result |
|---|---|
| Result archive | `results-final1.tar.gz` |
| Inventoried payload files | 123 |
| Total archive members | 124, including custody inventory |
| Raw payload bytes | 401,306,719 |
| Compressed archive bytes | 279,792,546 |
| Archive and extracted payload checks | Every count, size and SHA matches |
| Checkpoints | 15 selected + 15 last; last includes optimizer/RNG recovery state |
| Other unique outputs | Predictions, histories, summaries, teacher targets, timing, audits, source, launch/setup/operator records and logs |

The archive excludes already-retained public inputs/initializer, original teacher-feature input package, installed runtime and caches. Those are not missing newly generated results. Post-archive Mac verification and provider Stop receipts are separate local records, not falsely claimed to be inside the earlier archive.

Archive SHA256:

`7dbba2c4bd71153e81d3f5c2f6e06917a64f19929ae1b2c738b509f017d076cb`

Before stopping, Main notified the Initiator of exact instance **56172914**, the inventory, destination and successful verification. Stop was confirmed **once** in the authenticated Vast Console. A separate refresh and expanded instance panel showed **Current Status: Exited / Intended Status: Stopped** by **01:32:30 UTC / 09:32:30 Shanghai**. No Destroy, restart or other-host operation occurred. A retained stopped disk is not treated as permanent backup; the verified Mac copy is the off-instance custody.

Evidence: [Mac readback](../../outputs/preservation/flowers102_distillation_56172914_20261016/mac-readback.json), [independent JSON calculation](../../outputs/flowers102/distillation_56172914_20261016/independent-json-readback.json), [Stop intent](../../outputs/flowers102/distillation_56172914_20261016/stop-intent.json), [provider readback](../../outputs/flowers102/distillation_56172914_20261016/stop-readback.json), and [execution checkpoint](../../outputs/research_notes/2026-10-16_flowers102_distillation_execution.md). Reports were written locally after Stop; no GPU was retained for writing.

## 12. Source and artifact identities

| Item | SHA256 |
|---|---|
| Portable package-v2 archive | `8177057f084a05f35952cfc5b972fa071c16173d112acf007276abbb4719915d` |
| Package inventory | `85a9c1effb5fade3d011ebda2b760392d8f7185da79a421fbb73b7df988ad334` |
| Official train/validation manifest | `ec4681eacc89d32de1cb068974afbc20ded26d96ae0376f51e0e7ba51ca569de` |
| ImageNet MobileNet initializer | `047dcff4addef86ea5bc2eff13c9614dc11f47ab1160d0a71a25e7db994f4e1f` |
| Selected teacher head | `c979e1ee70ff87a0a2670ce05d5e1a19e41758c3a144adc84818f3fe4e4411ec` |
| Teacher feature journal | `462a048373e6b8f01538b211a74c374ad9cbeea64480caad4865ef6d73b8c336` |
| Reconstructed training-target table | `b95bc2be984885361bcb512bf65e57bda285ec5890d8668e726796b45f6b5eb0` |

Exact resource: instance 56172914; hostname `5ad268a278fb`; boot `5b8e6e41-dc9c-40a7-a5e4-1f02f3e5bfc4`; GPU `GPU-fc3028d9-8a8c-08b7-bca5-ec97761b378a`; provider host 86991 / machine 153585. Original remote root: `/workspace/flowers102_distill_56172914_20261016`. It is stopped; these identifiers are provenance, not instructions to restart it.

The sealed source is under [package-v2/code](../../outputs/flowers102/distillation_20261016/package-v2/code). Relevant files:

| Source | Responsibility |
|---|---|
| `experiments/flowers102/model.py` | Original Compact architecture, fixed views, supervised loss |
| `experiments/flowers102/run.py` | Data loader/evaluation and baseline utilities |
| `experiments/flowers102_distill/core.py` | Fixed grid, final-mixture KD, finite queue and shared selection |
| `experiments/flowers102_distill/targets.py` | Pinned teacher-feature/head reconstruction and train-only joins |
| `experiments/flowers102_distill/run.py` | Actual training, selected/last saves and same-host inference timing |
| `experiments/flowers102_distill/audit.py` | Native tensor, provenance, prediction, timing and paired audits |
| `experiments/flowers102_distill/launch.py` | Identity, original-clock authority, process supervision and timeout |
| `experiments/flowers102_distill/package.py` | Closed input package and byte-verifiable result preservation |
| `experiments/flowers102_distill/report.py` | JSON-only initial scientific report export |

The final archive also contains its source snapshot and operator scripts. The local [custody verifier](../../outputs/flowers102/distillation_56172914_20261016/verify_mac_custody.py) and [independent arithmetic helper](../../outputs/flowers102/distillation_56172914_20261016/reconcile_results.py) document the post-transfer checks. These are not instructions to rerun training or repeat a once-only preservation operation.

## 13. Assumptions, limitations and handoff

Observed class labels are treated as dataset reference labels, not newly verified botanical judgments. The teacher’s much broader pretraining remains an additional source of information. The DINOv2 curation used Flowers training images as a retrieval source; the [prior teacher methods](FLOWERS102_DINOV2_METHODS.md) retain that disclosure. This is not a representation trained only from ten labeled examples per class.

Validation selection, unequal four-versus-one setting opportunities, three-seed variability, ten-photo class samples and historical duplicate candidates limit the interpretation. The protocol establishes the result of this specific training intervention, not the best possible student, an isolated architectural cause, or a final held-test advantage. The local historical Compact results are kept separate from these fresh matched controls.

Affected rubric criteria: baseline strength, controlled methodology, implementation depth, reproducibility, complete evaluation, critical discussion and accurate attribution. Verification status: native audit and two local JSON/byte checks passed; no independent-person acceptance is claimed. Files added in closeout are the findings/methods/class reports and local verification/control records; current status, next actions, contribution, weekly and execution records are updated without erasing history. No scientific source was changed during the native run.

Next handoff: human review of the full findings and methods. Ordinary KD is a useful measured control for any later separately approved contribution study. No further fitting, test release, demo promotion or resource action is implied. Institutional submission and any required AI-assistance disclosure remain human responsibilities.
