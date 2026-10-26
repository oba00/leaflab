# Flowers 102 view-conditioned transfer — methods and reproducibility

16 October 2026 · Main Supervisor · Task: leaflab_flowers102_view_transfer_v1.

The fixed twelve-fit study is complete, audited and backed up. GPU instance 56207047 is independently verified Exited / Stopped, not deleted. See the [findings](FLOWERS102_VIEW_TRANSFER_FINDINGS.md) and [all-class appendix](FLOWERS102_VIEW_TRANSFER_CLASSES.md). This document records what actually ran, not a future proposal.

## 1. Question and four conditions

Can corresponding-view teacher supervision improve Compact beyond ordinary distillation, and does matching overview-to-detail changes in class preference add value beyond ordinary view matching?

| Arm | Identifier | Objective | Purpose |
|---|---|---|---|
| A | ordinary | G | Fresh ordinary output-distillation reference |
| B | view_matched | G + 0.25 V | Corresponding-view control |
| C | relative | G + 0.25 V + 0.10 R | Proposed relative-evidence coupling |
| D | disrupted | G + 0.25 V + 0.10 Rπ | Disrupted relative teacher/detail pairing |

Coefficients were fixed in the approved design, not selected from these outcomes. There was one recipe per arm, with seeds 17/29/43 in seed-major A/B/C/D order: **12 fresh fits**. All arms retain the same global teacher targets, temperature 4 and hard-label coefficient 0.75.

We did not change the student architecture, initialization source, labeled data, deployment views/fusion, optimization budget or selection rule. No DINO fine-tuning, new task images, crop search, gate, voting, coefficient sweep, replacement seed, native retry, tomato-demo change or protected-test evaluation occurred.

## 2. Data, labels and exposure

The pinned official Flowers 102 manifest contains 2,040 images:

| Population | Images | Images per class | Role |
|---|---:|---:|---|
| Official training | 1,020 | 10 | Student updates and teacher targets |
| Official validation | 1,020 | 10 | Per-fit epoch selection and development reporting |
| Official test | 6,149 | Unequal | Absent from execution package |

Zero-based classes 0–101, image IDs, labels, split roles, source sizes and hashes stay fixed. No relabeling, split reshuffle, train+validation refit or extra unlabeled training pool was introduced. Accuracy and macro recall coincide because validation class supports are equal.

Historical CPU intake decoded all 8,189 photos before these studies. It found no exact train–validation duplicates but recorded four same-class exact pairs: train 7307/test 7309, validation 8077/test 8067, test 7323/test 7328, and test 7885/test 7886. Twenty-two perceptual candidate pairs, including one train–validation candidate, were not adjudicated as confirmed duplicates. Physical-subject grouping is unknown. These are retained historical findings, **not fresh test inspection here**. [Preparation evidence](../../outputs/research_notes/2026-10-15_leaflab_flowers102_preparation.md).

Validation has already informed teacher-head selection, earlier KD selection, design and current selected epochs. Repeated seeds reuse the same 1,020 photos. This is not independent confirmation. A final-test method/selection/overlap policy remains a separate decision. DINO's broader pretraining and the previously disclosed Flowers training-split retrieval-source role remain part of teacher provenance; this is not learning the visual representation from only ten labeled examples per class.

## 3. Student architecture and exact image regions

Compact uses an ImageNet-pretrained MobileNetV3 Small encoder with 576-dimensional pooled features. Its overview head is 576→128→102 with SiLU. The detail branch uses a 128-dimensional projection, class classifier and class-specific attention across nine region logits. Final probabilities are the arithmetic average of overview and pooled-detail softmax outputs.

Every arm has **1,114,194 total / 953,474 trainable parameters**. Encoder blocks indexed 8 onward train; earlier weights and all BatchNorm running statistics remain frozen. Fits start from the same pinned ImageNet initializer and fresh heads, not an old trained KD checkpoint.

After EXIF orientation and RGB conversion, each photo yields the complete overview plus nine half-width/half-height boxes, using upper-left coordinates from {0, 0.25, 0.5} × {0, 0.25, 0.5}. Bounds use floor for upper-left and ceil for lower-right.

Each complete rectangle is directly bilinearly resized to **224×224 for Compact / 448×448 for the new teacher views**. No nested center crop, padding or random augmentation is used. Float32 [0,1] values use ImageNet mean (0.485, 0.456, 0.406), standard deviation (0.229, 0.224, 0.225).

This matches visible original-coordinate regions, not pixels or resolution. Direct-square resizing distorts aspect ratio. The aligned teacher preprocessing deliberately differs from the unchanged historical center-crop global targets.

## 4. Frozen teacher and separate target caches

The teacher is the generic official DINOv2 ViT-B/14 with the retained λ=10⁻⁶ 102-class linear head. The final normalized CLS token, x_norm_clstoken, has 768 dimensions. No extra unit normalization or feature standardization is added. Logits are z = f Wᵀ + b.

**Global targets:** retained center-crop features/head reconstruct exactly 1,020 training IDs × 102 scores, unchanged from ordinary KD. Four collateral validation rows in a boundary shard are filtered **before head arithmetic**. They do not become targets or an unlabeled training pool.

**Aligned targets:** the frozen encoder was loaded once for **10,200 observations**, ten views per training photograph. Fixed forward batches contain at most five views; this is the declared batch size, not an OOM retry. The teacher is released before student fits.

Every photo retains ten float32 feature vectors and float64 logits. Separate NumPy/PyTorch float64 head calculations agree within relative/absolute 10⁻¹⁰ tolerance. Student lookup uses detached float32 targets. The journal binds source hash, ID, label/split, oriented dimensions, crop bounds, view indices, input-tensor hashes, encoder/head identity and shard hash.

All 1,020 feature/logit shards, aggregate table and complete permutation schedule are retained. The native audit reconstructs logits from saved features/head and checks shard-to-aggregate equality. This verifies arithmetic and provenance, **not a second independent encoder inference pass or a label-quality adjudication**.

Extraction took **189.841 seconds** with peak allocated GPU memory **574,889,984 bytes**. Validation views = 0; test views = 0. Teacher crop reliability remains unmeasured.

## 5. Exact mathematical objective

Let s₀ be overview logits, sⱼ the existing individual detail logits, b the attention-pooled detail logits, y the training label, tᵍ the old global teacher logits, and t₀/tⱼ the aligned teacher logits. K=102 classes, T=4.

Deployment is unchanged:

\[
p=\tfrac12[\mathrm{softmax}(s_0)+\mathrm{softmax}(b)].
\]

Hard-label and global KD losses:

\[
H=\tfrac12[\mathrm{CE}(s_0,y)+\mathrm{CE}(b,y)],
\]
\[
K_{\rm KD}=T^2\mathrm{KL}\left(\mathrm{softmax}(t^g/T)\,\|\,\mathrm{softmax}(\log p/T)\right),
\qquad G=0.75H+0.25K_{\rm KD}.
\]

Log p is implemented with logaddexp of the two branch log-softmax values minus log 2—not averaged logits. Adding auxiliary terms does not renormalize the 0.75 hard-label coefficient.

Corresponding-view KD:

\[
V=\frac{T^2}{10}\sum_{j=0}^{9}
\mathrm{KL}\left(\mathrm{softmax}(t_j/T)\,\|\,\mathrm{softmax}(s_j/T)\right).
\]

It uses actual individual region logits, not a pooled answer repeated nine times.

Relative-evidence term:

\[
r^S_j=\mathrm{softmax}((s_j-s_0)/T),\quad
r^T_j=\mathrm{softmax}((t_j-t_0)/T),\quad
R=\frac{T^2}{9}\sum_{j=1}^{9}\mathrm{KL}(r^T_j\,\|\,r^S_j).
\]

For classes c,d, \(T\log(r_{j,c}/r_{j,d})\) equals their detail-minus-overview logit-margin change. These distributions are relative-evidence targets, not crop-membership confidence. Views may favor different classes.

Teacher terms are detached; gradients flow through both student overview and detail terms. Stable log-softmax/log-target KL sums classes, averages photographs and the specified views, with explicit T². All 102 classes participate; there is no evaluation-informed competitor selection or confidence gate.

**Limitation:** perfect per-view probability matching already implies R=0. R couples errors in information already supplied by V. It adds no teacher information, and equal scalar weights do not guarantee equal gradient norms.

### Disrupted mapping

For every training image and epoch, sort detail indices 1–9 by SHA256 of the UTF-8 string:

    flowers102-relative-evidence-v1|image_id|epoch|detail_index

Fields use unpadded decimal integers; epochs are 1–20. Break a hypothetical hash tie by index. Map each sorted index to the next, closing the cycle. This nine-cycle has no fixed points and uses each teacher detail once within that photo.

D changes only the teacher detail association inside R: tπ(j) replaces tⱼ while t₀ stays fixed. G and V remain unchanged. The saved schedule is identical across seeds and consumes no model/data-order RNG. It is not uniform sampling over all derangements. D is a control, not a post-hoc alternative selected to win.

## 6. Training, matching and selection

| Setting | Fixed value |
|---|---|
| Epochs / batch | 20 / 12 |
| Updates / presentations per fit | 1,700 / 20,400 |
| Optimizer | AdamW |
| Head / trainable encoder learning rate | 0.001 / 0.0001 |
| Weight decay | 0.0001 |
| Precision | float32; no mixed-precision training |
| TF32 / cuDNN benchmark | Disabled |
| Deterministic algorithms | Enabled |
| Loader workers / torch threads | 4 / 2 |
| Augmentation | Fixed original views and normalization only |
| Selection | Maximum validation accuracy; earliest exact tie |
| Recipe selection budget | One fixed setting per arm |

Full initial-state and twenty training-order digests agree across arms within each seed. The native audit reconstructs the initializer and checks frozen parameters/BN buffers in selected and last checkpoints. Every fit receives twenty validation opportunities.

All 240 epoch histories are present. Twenty-four selected/last checkpoints are retained. Last checkpoints include Adam state, CPU/CUDA/DataLoader RNG and full history. This preserves all unique final selected/last outputs of the declared retention policy, **not overwritten intermediate snapshots**.

## 7. Runtime and resource observations

One RTX 4090, 24 GB GPU memory, 50 GB allocated disk. Native runtime: Python 3.11.16, PyTorch 2.11.0+cu126, torchvision 0.26.0+cu126, CUDA runtime 12.6, NumPy 1.26.4, SciPy 1.17.1, Pillow 12.2.0; admitted driver 580.142. xFormers-disabled warnings were expected, not failures.

Fit times include training, repeated validation and checkpoint writes. MiB means allocated bytes / 1,048,576, not total device reservation.

| Arm | Seed | Fit elapsed seconds | Peak allocated training MiB |
|---|---:|---:|---:|
| A | 17 | 239.810 | 602.118 |
| B | 17 | 278.001 | 602.166 |
| C | 17 | 274.434 | 602.166 |
| D | 17 | 266.654 | 602.166 |
| A | 29 | 271.376 | 602.118 |
| B | 29 | 266.136 | 602.166 |
| C | 29 | 268.657 | 602.166 |
| D | 29 | 271.727 | 602.166 |
| A | 43 | 270.612 | 602.118 |
| B | 43 | 273.331 | 602.166 |
| C | 43 | 274.146 | 602.166 |
| D | 43 | 272.521 | 602.166 |

Sum: **3,227.403 seconds**. Extraction is separate. Worker release 06:02:41.581 UTC to supervisor completion 07:00:31.833 UTC was about **57 minutes 50 seconds**, including extraction, fits, timing and audit.

### Same-host deployment timing

Each selected checkpoint was loaded on the same host and measured on the first 100 sorted training IDs, batch one, after ten warm-ups. CUDA synchronization brackets timings. Full path includes byte read/hash, decode, preprocessing, transfer and forward, but excludes checkpoint loading, network requests, application server and UI overhead.

| Arm | Seed | Forward p50 / p95 ms | Full path p50 / p95 ms |
|---|---:|---:|---:|
| A | 17 | 6.328 / 6.577 | 21.692 / 23.102 |
| B | 17 | 6.358 / 6.623 | 21.866 / 23.214 |
| C | 17 | 6.365 / 6.612 | 21.969 / 23.502 |
| D | 17 | 6.341 / 6.603 | 23.764 / 24.923 |
| A | 29 | 6.347 / 6.596 | 23.601 / 25.382 |
| B | 29 | 6.350 / 6.578 | 21.839 / 23.509 |
| C | 29 | 6.359 / 6.590 | 21.826 / 23.085 |
| D | 29 | 6.359 / 6.591 | 21.780 / 23.192 |
| A | 43 | 6.344 / 6.582 | 21.793 / 23.046 |
| B | 43 | 6.348 / 6.609 | 21.901 / 23.353 |
| C | 43 | 6.357 / 6.613 | 21.880 / 23.300 |
| D | 43 | 6.325 / 6.364 | 23.599 / 24.879 |

Every checkpoint had peak allocated inference memory **98,816,000 bytes**. All raw timing observations and load times are retained; percentile arithmetic was audited. Small fluctuations are not a measured efficiency improvement. No fresh DINO timing occurred; historical cross-host/runtime timings are not a controlled benchmark.

### Last-epoch loss components

These are epoch-20 training averages, not selected-checkpoint validation losses. K/V/R include T². Total = 0.75H + 0.25K + βV + γR; D uses Rπ. Different total objectives are not directly comparable.

| Arm | Seed | Total | H | K | V | R or Rπ |
|---|---:|---:|---:|---:|---:|---:|
| A | 17 | 0.250832 | 0.000019 | 1.003272 | 0.000000 | 0.000000 |
| B | 17 | 0.763157 | 0.000019 | 0.903388 | 2.149183 | 0.000000 |
| C | 17 | 0.859795 | 0.000016 | 0.818597 | 1.921828 | 1.746764 |
| D | 17 | 0.871975 | 0.000016 | 0.815798 | 1.924860 | 1.867981 |
| A | 29 | 0.528199 | 0.054229 | 1.950109 | 0.000000 | 0.000000 |
| B | 29 | 0.740557 | 0.000014 | 0.842642 | 2.119543 | 0.000000 |
| C | 29 | 0.855432 | 0.000017 | 0.807557 | 1.906232 | 1.769719 |
| D | 29 | 0.869844 | 0.000018 | 0.811780 | 1.910564 | 1.892440 |
| A | 43 | 0.269887 | 0.000026 | 1.079471 | 0.000000 | 0.000000 |
| B | 43 | 0.711880 | 0.000011 | 0.794321 | 2.053165 | 0.000000 |
| C | 43 | 0.829683 | 0.000013 | 0.759243 | 1.851855 | 1.768988 |
| D | 43 | 0.842457 | 0.000013 | 0.758183 | 1.853345 | 1.895656 |

The table exposes scaling; it does not establish crop reliability or the cause of an accuracy gain. Full learning curves are in every retained history.json.

## 8. Verification and its limits

Before sealing, **104 generated/affected tests passed** for arithmetic, gradients, generated-image geometry, permutations, guards and deliberate corruption rejection. They were not replayed during monitoring and are not real-data performance evidence.

Native verification covered:

1. Fresh host/boot/instance/GPU identity, pinned runtime and complete package/input inventories.
2. Exactly 1,020 global training targets and 10,200 aligned views; no validation/test target IDs.
3. Feature/head arithmetic, finite arrays, aggregate/shard joins, geometry journals and full permutations.
4. All 12 fits, 20 epochs, 1,700 updates and 20,400 presentations; shared initialization/order.
5. Actual readback of 24 selected/last checkpoint tensors, metadata, shapes/dtypes/finiteness, frozen weights, and last Adam/RNG/history.
6. Prediction IDs/labels, final probability fusion/argmax, accuracy, macro recall, confusion matrices, all classes and four paired contrasts.
7. Twelve same-host timing records and percentile recomputation.
8. Clean worker/supervisor terminal evidence and no live owned groups before preservation.

The checkpoint audit does not rerun every saved validation prediction through the checkpoint. Timing loads every selected checkpoint and executes it on the declared training sample. No independent label adjudication is claimed.

The Mac then verified every archived/extracted count, size and SHA and ran the JSON-only metric audit. A further standalone standard-library calculation directly joined saved predictions and independently recomputed corrections/regressions, class supports, means and epoch selection without the project's metric helper. **No local real image, model, tensor or feature-array execution occurred.**

One read-only monitoring display initially treated completed.json as a dictionary rather than a list. Correcting that formatter did not affect native source, worker or outputs. No native failure, retry or lost fit was hidden.

## 9. Execution authority and shutdown

The human approved the study and supplied fresh SSH. Main imposed a conservative four-hour ceiling; this is **not represented as explicit numeric human approval**. The original provider start was 16 October 05:53:03.854 UTC, with research cutoff 09:33:03.854 and compute Stop cutoff 09:53:03.854. Neither was extended.

- Instance 56207047; provider host 55116 / machine 9956.
- SSH root@115.75.223.236:57174; hostname 001bfc99bf00.
- Boot ac8988f7-5b29-41b5-bf78-015b13827504.
- GPU GPU-543ab758-c559-ab14-7b5d-6e86c64d072f.
- Remote root: /workspace/flowers102_view_transfer_56207047_20261016.

Setup/upload happened once. Sole outer release: 06:02:39.604 UTC. Worker guard 2515/startticks13362741 and worker2516/startticks13362742 were tracked; independent GNU timeouts protected the deadline, not only heartbeats.

Supervisor exit0/completed wait: **07:00:31.833 UTC**. Live owned groups 2218/2497/2515 were absent before the once-only preservation. Mac verification completed **07:05:46.586 UTC**.

Main notified exact instance/inventory/destination/readback, then issued one Stop. A freshly reloaded authenticated provider page and expanded exact-instance details showed **Current Status Exited / Intended Status Stopped**, observed **07:07 UTC**. Never Delete or restart. The stopped disk is not permanent storage and may still incur storage charges.

[Stop intent](../../outputs/flowers102/view_transfer_56207047_20261016/stop-intent.json) and [provider readback](../../outputs/flowers102/view_transfer_56207047_20261016/provider-stop-readback.json) are saved outside the already-sealed archive. Reports were written locally after confirmed Stop.

## 10. Preserved inventory

Destination: /Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/outputs/preservation/flowers102_view_transfer_56207047_20261016

| Group | Files | Raw bytes |
|---|---:|---:|
| Selected/last checkpoints | 24 | 202,193,508 |
| Aligned teacher shards, aggregate, journal, schedule and receipt | 1,024 | 53,732,103 |
| Global targets and receipt | 2 | 851,619 |
| Source and generated tests | 41 | 265,249 |
| Operators, receipts and logs | 16 | 17,978 |
| Other run/control records, predictions, history, audit and timing | 51 | 118,078,431 |
| **Total payload** | **1,158** | **375,138,888** |

Archive: 1,159 members including custody inventory, **270,383,271 bytes**, SHA256:

    1c0bb1fc826762868d3e5b9d89e6a7015faad1559825448c7715f4c424cf6489

All unique newly retained results/targets/features/permutations/checkpoints/source/control records are included. Already-local public inputs/pretrained assets and disposable runtime were not duplicated into the result archive; the original input package remains locally available. Arrays are stored as bytes.

| Item | SHA256 |
|---|---|
| Package inventory | 7945aa584feaf983cba5a07600a844fdc7bf7811eb6aefa068b2099b79174bb3 |
| Train/validation manifest | ec4681eacc89d32de1cb068974afbc20ded26d96ae0376f51e0e7ba51ca569de |
| DINO encoder | 0b8b82f85de91b424aded121c7e1dcc2b7bc6d0adeea651bf73a13307fad8c73 |
| Linear head | c979e1ee70ff87a0a2670ce05d5e1a19e41758c3a144adc84818f3fe4e4411ec |
| Global targets | b95bc2be984885361bcb512bf65e57bda285ec5890d8668e726796b45f6b5eb0 |
| Aligned targets | 64c6b66bc674426064061a418145e45f05f7a78494d9e1484d86b63f51b981e9 |
| View journal | e38e66174a85a07243c4dd8cdb16625ab44672e4df34a04ccd4274221fb77c44 |
| Permutations | 7f6cc0104fb35d73e6fac6124385ab993616e40cc878be762d8f14d4b917a10b |

Full [custody inventory](../../outputs/preservation/flowers102_view_transfer_56207047_20261016/retained/CUSTODY_INVENTORY.json) and [Mac receipt](../../outputs/preservation/flowers102_view_transfer_56207047_20261016/mac-readback.json) establish byte identity, not label validity or publisher-signed attestation.

## 11. Source map

Exact source is in [retained/source](../../outputs/preservation/flowers102_view_transfer_56207047_20261016/retained/source).

| File under experiments/flowers102_view_transfer | Responsibility |
|---|---|
| core.py | Recipe, objectives, permutations and contrasts |
| views.py | Original-coordinate geometry |
| targets.py | Train-only extraction and cache audit |
| run.py | Training, selection and inference timing |
| audit.py | Native tensors, provenance, metrics and paired joins |
| package.py | Inventories and terminal preservation |
| launch.py | Exact-host/fixed-deadline guarded launch |
| report.py | JSON-only all-seed/class reporting |

Unchanged dependencies reside in experiments/flowers102, flowers102_distill and flowers102_dino. Retained [recipe](../../outputs/preservation/flowers102_view_transfer_56207047_20261016/retained/run/recipe.json), [binding](../../outputs/preservation/flowers102_view_transfer_56207047_20261016/retained/run/binding.json) and [launch](../../outputs/preservation/flowers102_view_transfer_56207047_20261016/retained/launch.json) make the protocol inspectable.

This document does not authorize a rerun. Native reproduction needs fresh bounded authority; stopped hosts must not restart automatically. Mac scope stays byte/JSON-only.

## 12. Attribution, claims and handoff

Temperature-scaled KD is established work, credited to [Hinton, Vinyals and Dean (2015)](https://arxiv.org/abs/1503.02531). Consistent teacher/student views are an established design choice, discussed by [Beyer et al., CVPR 2022](https://arxiv.org/html/2106.05237v2). B is a useful control, not LeafLab's invention.

The teacher is credited to [Oquab et al., DINOv2](https://arxiv.org/abs/2304.07193). Related relational/logit alignment includes [Jin, Wang and Lin, Multi-Level Logit Distillation, CVPR 2023](https://openaccess.thecvf.com/content/CVPR2023/html/Jin_Multi-Level_Logit_Distillation_CVPR_2023_paper.html). This was not an exhaustive novelty review.

The fixed C formulation adds a measured validation gain over B, but its near-tie with D does not establish the intended correspondence-specific mechanism. Passing the development floor is not significance, firstness or final-test confirmation.

**Rubric impact:** experimental design, implementation, reproducibility, critical discussion and attribution. **Assumptions:** official labels/splits accepted; crop reliability and physical-subject independence not newly verified. **Self-review:** all seeds/controls accounted for, target exposure bounded, native evidence distinguished from generated tests, custody and Stop checked. Main self-review is not independent-person approval.

**Files changed:** findings, methods, class appendix, compact execution/project/status/next/contribution/weekly records and local closeout receipts. Experimental source, prior results, demo and protected test were not altered during closeout. **Next handoff:** human review; no automatic new experiment, test release or promotion.

