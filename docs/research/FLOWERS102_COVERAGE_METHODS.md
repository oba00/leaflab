# How the Flowers 102 coverage comparison was run

15 October 2026 · Task `leaflab_flowers102_coverage_v1`

This document records the completed experiment, not a proposed run. For the outcome and every fit, see [Findings](FLOWERS102_COVERAGE_FINDINGS.md). **Aligned coverage averaged 84.84% validation accuracy versus 87.12% for original Compact; the proposed improvement was not supported.**

## 1. Research question and scope

Does explicitly accounting for overlap among detail-crop spatial supports improve flower recognition beyond original full Compact, ordinary dense attention, shuffled geometry and learned positional preference?

The intervention was confined to detail aggregation. The whole photograph, crop layout, pretrained backbone family, supervised labels, training loss and final overview/detail fusion remained fixed. No Qwen model, teacher, crop selector, new dataset, augmentation policy or additional objective was introduced. The existing tomato demo and earlier experiments remained unchanged.

The five conditions and three seeds were fixed before this run. All 15 fits were completed; no condition was removed or replaced after seeing its score.

## 2. Data and evaluation roles

| Item | Actual treatment |
| --- | --- |
| Dataset | Oxford Flowers 102, existing verified local intake |
| Classes | 102; model labels 0–101 map to official IDs 1–102 |
| Training | Official 1,020 images, ten per class |
| Validation | Official 1,020 images, ten per class |
| Test | Official 6,149 images; zero test payloads in the GPU package |
| Labels/splits | Official assignments preserved; no outcome-driven relabeling or removal |
| Checkpoint selection | Highest validation accuracy, earliest epoch on a tie |
| Reported population | The same 1,020 validation image IDs across all arms and seeds |

Each training read checked the image's expected byte count and SHA-256 against the admitted manifest. Prediction records bind image ID, original image hash, class, split, geometry and checkpoint identity. These joins prevent accidental comparison of different image sets.

The earlier CPU intake checked all 8,189 images for decoding and duplicate candidates. That historical preparation did not use model predictions. This training package included only train/validation payloads; this comparison performed no test inference, test tuning or test case inspection.

### Existing data-quality limitations

The prior intake recorded four same-class exact duplicate pairs: train image 7307/test 7309; validation 8077/test 8067; test 7323/test 7328; and test 7885/test 7886. There were **no exact train–validation duplicates**. Perceptual-hash screening also flagged 22 candidate pairs, including one train–validation candidate; these were not adjudicated as confirmed duplicates. Physical-subject independence and overlap with pretraining data remain unknown.

These limitations were disclosed, not repaired after observing accuracy. The official split stayed intact. A future final-test protocol needs a frozen overlap/sensitivity policy before accessing outcomes. See the [original intake record](../../outputs/research_notes/2026-10-15_leaflab_flowers102_preparation.md) for source attribution and screening details.

## 3. Image inputs and geometry

Every image produced ten views:

1. The entire photograph.
2. Nine overlapping rectangular detail crops: horizontal and vertical starting positions each in `{0, 0.25, 0.5}`, with nominal width and height `0.5` of the image.

The renderer applies EXIF orientation, converts to RGB, then uses the actual oriented width and height. Left/top crop coordinates are rounded down and right/bottom coordinates rounded up. Every view is resized to **224 × 224** with bilinear interpolation, scaled to `[0,1]`, and normalized using means `(0.485, 0.456, 0.406)` and standard deviations `(0.229, 0.224, 0.225)`.

The feature grid was measured from the encoder rather than assumed. It was **7 × 7**, with 576 channels. The dense variants therefore aggregate **9 × 7 × 7 = 441 detail descriptors**. Original Compact aggregates nine descriptors after spatial average pooling within each crop.

For coverage calculations, each crop's actual integer pixel rectangle is partitioned into a continuous 7 × 7 grid and mapped back to normalized image coordinates. The resulting rectangles are **assigned sampling supports, not exact CNN receptive fields**. Receptive fields can extend beyond a cell; the method does not claim to measure their actual overlap.

Geometry is cached outside the model forward pass, keyed by oriented image dimensions, integer crop bounds and measured grid. Rounded geometry can differ slightly between image sizes. The geometry cache is bounded; it does not use image labels or validation outcomes.

## 4. Model and five aggregation conditions

The Flowers model reuses the Compact architecture pattern with an **ImageNet-pretrained MobileNetV3 Small** encoder and fresh 102-class heads. It does not reuse a trained tomato disease classifier.

The overview head is `576 → 128 → 102` with SiLU. The detail feature head is `576 → 128` with SiLU; separate linear heads produce 102 classwise attention scores and 102 classwise values. The encoder is shared between views.

### A — Original full Compact

Each detail crop's 7 × 7 map is globally averaged before the nonlinear detail feature head. For class `c`, attention normalizes over the nine crop descriptors, and the detail logit is their attention-weighted value sum.

This is the unchanged original full-Compact computation and the baseline the candidate must beat.

### B — Dense ordinary attention

The same nonlinear feature, score and value heads are instead applied pointwise to all 441 detail descriptors. For slot `i` and class `c`, let the outputs be score `a_ic` and value `v_ic`:

\[
\alpha_{ic}=\frac{\exp(a_{ic})}{\sum_j\exp(a_{jc})},\qquad
z_c=\sum_i\alpha_{ic}v_{ic}.
\]

Changing the order of spatial pooling and nonlinear heads changes the computation. B is therefore a newly trained dense model, not a claim to have recovered hidden spatial behavior from the original model.

### C — Aligned coverage weighting

For assigned support rectangle `R_i`, define its uniform sampling density and total density:

\[
d_i(u)=\frac{\mathbf{1}[u\in R_i]}{|R_i|},\qquad
D(u)=\sum_j d_j(u).
\]

The fixed weight assigned to descriptor `i` is:

\[
w_i=\int_{\cup_j R_j}\frac{d_i(u)}{D(u)}\,du.
\]

Weights are computed by an axis-aligned rectangular arrangement: densities are constant within each arrangement cell, so the implementation sums cell area multiplied by the local normalized density share. Computation uses stable float64 geometry arithmetic; positive finite weights are required, with no arbitrary epsilon repair. Their sum equals the union area up to numerical rounding.

The attention becomes:

\[
\alpha^{C}_{ic}
=\frac{w_i\exp(a_{ic})}{\sum_j w_j\exp(a_{jc})}
=\operatorname{softmax}_i(a_{ic}+\log w_i),\qquad
z^{C}_c=\sum_i\alpha^{C}_{ic}v_{ic}.
\]

The prior is shared across classes and depends on geometry, not disease/flower labels or learned image content. Its purpose is to test whether this particular coverage correction provides a useful recognition prior.

### D — Shuffled coverage

D uses the same positive weight multiset as C but permutes its positions with one fixed permutation, generated using seed **20261015** in crop/row/column order. This permutation is independent of training seeds 17/29/43 and is checked to change each image's weight assignment. All other dense computations are unchanged.

This tests whether aligning weights to the actual geometry is useful, rather than merely imposing some fixed nonuniform positional preference.

### E — Learned positional bias

E uses ordinary dense scores plus a trainable scalar `b_i` for each of the 441 slots:

\[
\alpha^{E}_{ic}=\operatorname{softmax}_i(a_{ic}+b_i).
\]

The bias is shared across classes, initialized to zero, and receives the same learning rate and weight decay as other head parameters. It adds **441 trainable parameters**.

For any fixed geometry, setting `b_i = log(w_i)` represents C's attention prior. This is why E is an important control against a claim of unique expressivity. A single shared bias need not exactly match every image's slightly different pixel-rounded weights; the implementation retains those actual geometry differences.

### Numerical and mathematical limits

Attention scores are centered before adding geometry or position, then pooled using stable softmax. Training used float32. Generated numerical tests support the implemented formula, not a claim of universal duplicate invariance or improved classification. The supplied counterexample to universal duplicate invariance remains acknowledged. The coverage supports are not exact receptive fields, and a valid weighting identity does not prove that its output is more accurate.

## 5. What was matched during training

| Setting | Frozen value |
| --- | --- |
| Conditions × seeds | A–E × 17, 29, 43 = 15 fresh fits |
| Initialization | One shared initial model state per seed, copied across A–E |
| Optimizer | Fresh AdamW for every fit |
| Head / trainable encoder learning rates | 0.001 / 0.0001 |
| Weight decay | 0.0001 |
| Trainable encoder blocks | MobileNet feature blocks 8 onward |
| BatchNorm running statistics | Frozen in every condition |
| Epochs / batch size | 20 / 12 |
| Updates | 85 per epoch; 1,700 per fit |
| Training image presentations | 20,400 per fit; 306,000 over all 15 fits |
| Data order | Same seeded training order within each seed; checked by epoch hashes |
| Precision | Float32; TF32 disabled |
| Augmentation | None beyond the original fixed views and normalization |
| Data loading | Four workers, pinned memory, two framework CPU threads |
| Selection | Earliest maximum validation accuracy among 20 epochs |

A–D each have **1,114,194 total / 953,474 trainable parameters**. E has **1,114,635 total / 953,915 trainable parameters**. Matching parameter values and update budgets does not make the computations identical: A pools spatially before the detail heads, while B–E apply those heads at 441 positions. E's extra parameters are explicitly counted.

Each fit reset its optimizer, framework RNGs and loader generators. Checkpoints record shared-initialization digests, training-order hashes, selected epoch, source/input bindings and actual grid shape. The audit checked these matches rather than relying only on equal seed names.

## 6. Loss, prediction and checkpoint selection

The unchanged training loss is:

\[
\mathcal{L}=\tfrac12\operatorname{CE}(z^{overview},y)
+\tfrac12\operatorname{CE}(z^{detail},y).
\]

Prediction uses fixed equal probability fusion:

\[
p=\tfrac12\operatorname{softmax}(z^{overview})
+\tfrac12\operatorname{softmax}(z^{detail}),\qquad
\hat y=\arg\max_c p_c.
\]

There is no calibrated confidence claim, learned fusion gate, class-score offset or label-informed crop selection. Validation ran after every epoch. The first strictly highest accuracy checkpoint was saved as `selected.pt`; `last.pt` retained the epoch-20 model plus optimizer, CPU/CUDA/loader RNG states and history. No partial-run stitching or automatic retry was used.

Selected validation prediction files retain all 102 overview/detail logits and fused probabilities, plus attention and values for the **predicted class only**. They do not retain all 102 classes' full spatial attention tensors. The audit reconstructs fusion and the saved predicted-class pooling without claiming a new inference run.

## 7. Measurement and reporting calculations

Accuracy is correct predictions divided by 1,020. Class recall is correct predictions in that class divided by ten. Macro recall averages the 102 class recalls. Equal class supports make accuracy and macro recall numerically equivalent here.

Condition means are arithmetic means across the three seeds. Reported seed standard deviations use the sample denominator `n−1`. They describe observed seed variability, not uncertainty from three independent datasets.

For each seed and control, C's correction count is `control wrong AND C correct`; its regression count is `control correct AND C wrong`. Their difference must equal C's correct-count advantage, and dividing by 1,020 gives the accuracy difference. Joins require identical image IDs, hashes and labels.

Class-level summaries average recall across seeds. Tables of largest class changes are descriptive selections made after seeing results; they are not new confirmatory hypotheses. The report performs no bootstrap, significance test, sweep, model execution, image review or relabeling.

All reporting arithmetic is reproduced by the [JSON-only analysis script](../../outputs/flowers102/coverage_56068662_20261015/analyze_results.py). Its [output](../../outputs/flowers102/coverage_56068662_20261015/findings-analysis.json) includes source-JSON hashes, every fit, all pairwise case IDs and all 102 class summaries. It reads retained predictions; it does not load checkpoint tensors or decode images.

## 8. Actual execution and resource observations

The sole run used **RTX 4090 instance 56068662**, with 24 GB-class VRAM and 50 GB provisioned storage. Source, data and initializer were packaged before execution. No new public image/model acquisition occurred on this instance.

Runtime: Python **3.11.15**, PyTorch **2.11.0+cu128**, torchvision **0.26.0+cu128**, CUDA **12.8**, cuDNN runtime code **91900**, NumPy **1.26.4**, Pillow **12.2.0**, SciPy **1.17.1**, driver **580.159.03**. The retained inventory contains the exact installed package list.

| Event | Actual record, UTC on 15 October |
| --- | --- |
| Sole training release | 08:46:03 |
| Worker finished, exit 0 | 10:07:28 |
| Native audit completed | 10:07:51 |
| Mac full byte/JSON verification | 10:13:22 |
| Exact provider Exited / Stopped confirmed | By 10:14:46 |

The sum of recorded fit elapsed times is **4,871.98 seconds**. Setup previously completed once in **66.10 seconds**. Independent OS timeouts bounded the worker and audit against the original, nonrenewing resource window. No timeout fired during this completed run; no fit needed a retry.

| Condition | Mean fit seconds | Peak PyTorch allocated memory |
| --- | ---: | ---: |
| A — Original | 318.49 | 588.10 MiB |
| B — Dense | 324.44 | 615.15 MiB |
| C — Coverage | 327.41 | 615.20 MiB |
| D — Shuffled | 326.47 | 615.20 MiB |
| E — Position | 327.19 | 615.16 MiB |

These are observed end-to-end fit measurements, including data loading, validation and checkpoint work. They are not isolated inference latency, proof of maximal GPU utilization, or a fair cross-version hardware benchmark. Single utilization snapshots were not interpreted as stalls; actual epoch progress established continued work.

## 9. Verification, backup and exact Stop

Before release, the affected generated suite had **51 passing checks** and the sealed package passed complete byte readback. Those prior source tests were not replayed during this completed run and are not substituted for native results.

After training, the existing audit verified:

- Exactly all five conditions and all three seeds, with no missing or duplicate fit.
- Twenty epochs, 1,700 updates and 20,400 training presentations per fit.
- Input/label/split/geometry joins, probability fusion and saved predicted-class pooling.
- Recomputed accuracy, class metrics, earliest checkpoint selection and cross-arm initialization/order matches.
- Both selected and last checkpoint hashes; native tensor keys, shapes, dtypes and finiteness.
- Model metadata, fixed permutation, optimizer treatment and last-checkpoint RNG/history records.

The worker exited cleanly. Main independently confirmed the released processes and owned groups were absent. The one-shot preservation operator then assembled **124 payload files**, totaling **739,854,726 raw bytes**, into an archive of **394,581,347 bytes** with **125 members** including its inventory.

Archive SHA-256:

```text
4e93a5709cb03429d0c6e3febe410e69fb51af1e4f7e97379b404ecc5eee63b7
```

Destination: `outputs/preservation/flowers102_coverage_56068662_20261015/` in this project. It includes the archive, safely extracted retained files, remote readback, local readback and exact Stop record. Both archive members and extracted files were checked for every count, size and hash. The Mac independently recomputed JSON metrics and compared them with the retained native audit. Real checkpoint tensors were loaded only on the remote Linux instance.

The backup covers unique results, selected/last models, optimizer/RNG state, predictions, histories, logs, sources and operator controls. It deliberately excludes the already-retained input package, public pretrained initializer, installed runtime and caches. Those exclusions are not missing experimental results.

After the user was notified of exact instance, inventory, destination and successful readback, Main submitted **one Stop** through the authenticated Vast console. A separate page reload and expanded exact-instance card confirmed **Current Status: Exited / Intended Status: Stopped**. No Destroy, restart, other-host operation or credential transfer occurred. A stopped provider disk is not the backup; verified Mac custody is.

## 10. Source provenance and reproduction

Use the retained executed source rather than assuming a later working-tree version is identical:

- [Executed source directory](../../outputs/preservation/flowers102_coverage_56068662_20261015/retained/source/)
- `experiments/flowers102/model.py`: unchanged original model, views and loss.
- `experiments/flowers102_coverage/coverage_math.py`: preserved supplied v2 numerical reference.
- `views.py`, `pooling.py`, `model.py`: actual geometry joins, stable pooling and A–E definitions.
- `run.py`, `audit.py`, `package.py`, `launch.py`: fixed queue, accounting, audits and bounded release.
- [Executed recipe](../../outputs/preservation/flowers102_coverage_56068662_20261015/retained/run1/run/recipe.json) and [runtime/input binding](../../outputs/preservation/flowers102_coverage_56068662_20261015/retained/run1/run/binding.json).
- [Preparation and generated verification](../../outputs/research_notes/2026-10-15_leaflab_coverage_run_preparation.md).
- [Supplied-proposal review, prior-art references and mathematical limitations](FLOWERS102_COVERAGE_PROPOSAL_REVIEW.md).

Key scientific identities:

| Artifact | SHA-256 |
| --- | --- |
| Executed input/source archive | `0e53a83b6ab132985eb99ec2b4ed3f00741491b3857ae29f26862456a29cea61` |
| Package inventory | `a223be56397335b296f124763fda601e23c5b286f0e737615f18c2689bd1b574` |
| Input manifest | `ec4681eacc89d32de1cb068974afbc20ded26d96ae0376f51e0e7ba51ca569de` |
| MobileNet initializer | `047dcff4addef86ea5bc2eff13c9614dc11f47ab1160d0a71a25e7db994f4e1f` |
| Original Compact source | `d588159d1336d098ec6e0c39fc58575937cb7c5a82a7e9b6e010ca22607dcad1` |
| Supplied v2 mathematics | `63b1bf6438053058b47a7a2c75c1819d0afb17c221353b904349a35b1e6eac12` |

The proposal and v2 reference were supplied by the user and are preserved with attribution. This work integrated and tested that proposal; it does not claim invention of attention, integration weights, positional priors or a universally invariant algorithm. Main performed source/result self-review, not independent-person peer review. No publication-firstness, grade or institutional approval claim is made.

## 11. Handoff

The completed evidence supports retaining original full Compact and rejecting promotion of this coverage variant. It does not authorize another GPU run or opening the test set. The next action is human review of [Findings](FLOWERS102_COVERAGE_FINDINGS.md), not an automatic new experiment.

Affected rubric criteria: methodology and controls, implementation depth, evaluation and discussion, reproducibility, attribution. Files changed for this closeout: the two requested reports, reporting script/output, custody/Stop receipts and compact project records. Trained source/results, original tomato demo, prior experiment records and test access policy are unchanged. Self-review checks numerical agreement, all-seed coverage, negative outcomes, provenance and the distinction between implementation success and contribution success.
