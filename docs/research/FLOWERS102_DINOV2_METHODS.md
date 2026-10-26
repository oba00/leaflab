# Flowers 102 frozen-DINO recognizer: methods and reproducibility

Completed 16 October 2026 (Shanghai). Companion: [full findings](FLOWERS102_DINOV2_FINDINGS.md).

## 1. Question and scope

Does a substantially different frozen pretrained visual representation produce
a stronger Flowers recognizer than retained original Compact under the declared
downstream train/validation protocol?

Stage 1 builds a complete alternative recognizer: one deterministic image view,
generic DINOv2 ViT-B/14 and a fitted 102-class linear classifier. It does not
train a student, fine-tune DINO, use an oracle crop, change Compact or alter the
tomato demo. The linear algorithm is established, not a novelty claim.

## 2. Data, labels and split integrity

We reused the official Flowers 102 split: **1,020 training and 1,020 validation
photographs**, ten per class in each population. All **6,149 protected test
photographs were excluded from the execution package**. Class indices are 0–101.
Training and validation were joined by exact image ID, bytes/hash and label;
no evaluation photographs were moved into training.

The earlier CPU intake had decoded all 8,189 images before these experiments.
It recorded no exact train–validation duplicates. Four same-class exact pairs
were recorded: train 7307/test 7309; validation 8077/test 8067; test 7323/test
7328; and test 7885/test 7886. Perceptual-hash screening flagged 22 candidate
pairs, including one train–validation candidate; these were not adjudicated as
confirmed duplicates. Physical-subject independence is unknown. This run did
not inspect protected-test outcomes or retrospectively remove difficult cases.
A future final-test protocol needs an overlap/sensitivity policy fixed first.
See the [historical intake](../../outputs/research_notes/2026-10-15_leaflab_flowers102_preparation.md)
and [previous methods](FLOWERS102_COVERAGE_METHODS.md).

These validation photographs are already exposed development data and select
regularization here. They cannot also be called independent final confirmation.

## 3. Encoder and deterministic input

- Official **generic DINOv2 ViT-B/14**, not tomato-adapted or a third-party
  Flowers-fine-tuned checkpoint: 12 blocks, width 768, **86,580,480 frozen
  parameters**. Strict checkpoint loading and no register tokens.
- Evaluation/inference mode with no encoder updates. FP32 encoder, TF32 off;
  no xFormers dependency. Original author positional-embedding configuration.
- Read and hash-check original bytes; apply EXIF orientation, convert to RGB,
  aspect-preserving resize to short side **448**, bicubic/antialiased, then
  center crop **448 × 448**.
- Pixels scaled to [0,1]; means `(0.485, 0.456, 0.406)`, standard deviations
  `(0.229, 0.224, 0.225)`.
- Feature: `x_norm_clstoken`, final LayerNorm CLS token, 768 dimensions. No extra
  unit normalization, feature standardization, PCA or crop search.

The once-only cache has 2,040 rows bound to model, code, recipe, image identity
and split. Extraction used batch 16, two numerical threads and synchronous
preprocessing with zero loader workers. The predeclared OOM-only reduction to
batch 8 was **not used**. Extraction completed in 49.3308 seconds. Arrays were
later retained as archive bytes on Mac, not loaded for local model execution.

## 4. Classifier objective, fitting and selection

For frozen feature `z_i`, label `y_i`, weight matrix `W` (102 × 768), and bias
`b` (102), minimize using training examples only:

\[
L(W,b)= -\frac{1}{1020}\sum_i
\log\operatorname{softmax}(Wz_i+b)_{y_i}
+\frac{\lambda}{2}\lVert W\rVert_F^2.
\]

The bias is unpenalized. There are **78,438 fitted classifier parameters**.
Each setting starts independently from zero coefficients. The seven fixed
penalties were `1e-6, 1e-5, 1e-4, 1e-3, 1e-2, 1e-1, 1`.

Fitting uses float64 and analytic gradients with unbounded SciPy L-BFGS-B:
`maxiter=2000`, `maxfun=10000`, `ftol=1e-12`, `gtol=1e-7`, `maxls=50`.
Validation labels never enter the objective. An iteration/evaluation limit could
receive one logged same-budget continuation. **All seven fits converged on the
first attempt**, so no continuation occurred. Larger penalties converged by
relative objective reduction; not every final gradient was below `gtol`.

After all fits, select highest validation correct count, then lowest validation
NLL, then largest penalty. Winner: index 0, lambda `1e-6`, 1,016 correct; every
other setting had 1,015. No train+validation refit, grid extension or artificial
seed repetition. All coefficients, convergence traces and train/validation
probability arrays are retained, not just the winner.

Accuracy and macro recall are accompanied by NLL and multiclass Brier score.
Macro recall averages the 102 class recalls and equals accuracy for this
balanced validation split. NLL averages negative log true-class probability;
Brier averages the sum of squared errors across all 102 class probabilities.
These are not separately validated user-facing confidence percentages.

## 5. Comparators and fairness

All three retained **original Compact** seeds 17, 29 and 43 from the completed
coverage comparison were included—not dense/coverage/gate variants. No baseline
was retrained, replaced or selected to flatter DINO. Seed 29 was strongest at
902/1,020. Checkpoint hashes and exact ID/hash/label joins were checked. Accuracy
comparison uses historical audited validation predictions; strict native
checkpoint loading was also checked for the timing pass.

Compact keeps its original ten 224-pixel views: whole photograph plus nine
detail crops, original preprocessing and equal branch fusion. Its checkpoint
was selected over 20 epochs per seed; DINO selects seven head settings.
Architecture, pretraining, processing and selection budgets differ. This is a
**practical system comparison**, not an architecture-only causal comparison or
a claim that the retained Compact recipe is its best possible recipe.

All paired corrected/regressed IDs and class counts are retained. The same
1,020 images occur in all three comparisons, not 3,060 independent cases. No
post-hoc significance claim is made from this development-selected population.

## 6. Measured latency, memory and runtime

On the same RTX 4090, all recognizers used the first **100 sorted training
image IDs**, chosen without outcome labels, at batch one after ten warm-ups.
One synchronized pass measured forward and full pipeline on the same invocation.
Full pipeline includes byte reading/hash, decode, preprocessing, CPU-to-GPU
transfer and model/head forward. Loading is measured separately. Network, UI
and service concurrency are excluded. Median and p95 are recomputed from all
100 saved observations. DINO's forward includes its float64 classifier.

Peak allocated memory is PyTorch's allocator high-water mark, not total device
memory or model-download size. Reserved memory is retained too, but depends on
allocator history. Measurements describe this host/pass, not multi-device or
cross-version training benchmarks. All four cost records appear in Findings.

Actual runtime: Python **3.11.16**, PyTorch **2.11.0+cu126**, torchvision
**0.26.0+cu126**, NumPy **1.26.4**, SciPy **1.17.1**, Pillow **12.2.0**; driver
**560.35.03**. GPU RTX 4090, 24,564 MiB; CPU Xeon E5-2680 v4. Provider displayed
14 CPU/32.1 GB RAM while cgroup limits differed; both observations remain in the
execution record. The task used two numerical threads, not host-wide resources
as an entitlement.

## 7. Execution and honest failure history

Times below are UTC on **15 October 2026**; Shanghai is eight hours later.

| Event | Observed time |
| --- | --- |
| Original provider start | 16:27:12.978678 |
| Guarded setup issued | 16:35:12 |
| Setup clean completion | 16:39:23 |
| Sole outer run release | 16:40:32 |
| Sole native worker release | 16:40:36 |
| Run and final audit clean completion | 16:42:10.908 |
| Mac member-by-member readback | 16:51:48 |
| Single authorized Stop submitted | 16:52, minute precision |
| Refreshed provider Exited/Stopped | 16:53, minute precision |

No OOM, optimizer continuation, hidden native retry, model substitution or
scientific change occurred. Worker summary elapsed was 76.78 seconds, excluding
setup, final audit and backup. Supervisor exit was zero after the audit.
Independent OS timeouts bounded the original approved execution window;
scheduled checks were not the only safety control.

One read-only status SSH connection hung; a bounded read succeeded and the
exact owned local client was reaped. An initial small receipt transfer used
unsupported brace expansion and failed; a bounded root-JSON transfer succeeded.
Neither repeated native work. Final archive transfer was unusually slow; the
alternate relay failed before identity. Main retained the 9,139,200-byte prefix,
terminated only exact owned local transfer clients, fetched four disjoint
remaining byte ranges, and reconstructed the exact archive. Every full/member
hash passed. Network root cause remains unknown; no system-network settings or
credentials changed. This recovery and its partial files remain recorded.

## 8. Audit, backup and compute Stop

Before execution, **55 generated/affected tests passed** in 16.59 seconds and
the input package passed member-by-member readback. These completed checks were
not replayed or substituted for real native results.

The remote audit independently reconstructs all seven heads' probabilities from
features/coefficients and checks selection, all class metrics, paired comparisons,
native checkpoint provenance and timing. It confirms 2,040 features, seven heads,
three comparisons and four cost records; no test access.

After all owned live groups were independently absent, one preservation operation
archived unique artifacts, source, operators, logs, authority and control history.
Destination readback on Mac verified **213 payload files / 214 archive members**,
**35,947,250 raw bytes**, **23,645,466 compressed bytes**, and every member SHA.
Archive SHA-256:
`8c007f06449801752234514a3f7f92f9049007446e869e9dc8a388ebfa0cc060`.

The archive includes features, heads, predictions, predictor, source and logs;
public data/backbone/runtime were not redundantly copied. Required input/model
bytes are already in the prepared local kit. Seventy-six readable files were
extracted. Mac result work used bytes and JSON only—no real image, model or
tensor execution.

A separate standard-library JSON check recalculated all 1,020 selected rows,
metrics, three paired joins/case lists, per-class counts, seven setting records
and four timing percentiles. It passed. This is separate arithmetic, **not an
independent-person review**.

The human received exact instance/inventory/destination/readback notification
before Stop. Main submitted **one Stop** for **56122874**, reloaded the provider
page, and verified **Current: Exited / Intended: Stopped**, host 97910, machine
29430. No Destroy or other-host action. Stopped overlay is not permanent backup
or guaranteed restart. Reports were written locally after compute was off.

## 9. Integrity and reproduction evidence

| Artifact | SHA-256 or source revision |
| --- | --- |
| Official DINO author revision | `7764ea0f912e53c92e82eb78a2a1631e92725fc8` |
| Generic B/14 weights, 346,378,731 bytes | `0b8b82f85de91b424aded121c7e1dcc2b7bc6d0adeea651bf73a13307fad8c73` |
| Package inventory | `579dbb1db2a40c1c94d918337f89e5fc9c7f5559ecb567727404b19de0bf4374` |
| Train/validation manifest | `ec4681eacc89d32de1cb068974afbc20ded26d96ae0376f51e0e7ba51ca569de` |
| Compact 17 checkpoint | `cacd4e074daa2130d31897a599ef046a1177b3a197e26890952b94c744676fb8` |
| Compact 29 checkpoint | `9fae664099b34893e1ef75f717c857f24e7a48db4b487dd22f34dff2a645c0ec` |
| Compact 43 checkpoint | `bb99ef71e4c49982f11fbc5551b4acae7327436a06b9792c01e710f1043e264f` |

Hashes are byte-integrity records, not publisher signatures. Author license/source
are retained. The [readiness record](FLOWERS102_DINOV2_READINESS.md) links the
portable kit/run guide. Its pre-execution pending statements are historical;
the completion addendum and this record govern.

- [Sealed scientific source](../../outputs/flowers102/dinov2_20261015/package-v1/code/experiments/flowers102_dino/):
  `core.py` (fitting/metrics), `native.py` (image/model/timing), `cache.py` (bound
  features), `run.py` (queue), `audit.py` (reconstruction), `launch.py` (guard),
  `assets.py`/`package.py` (integrity), `report.py` (JSON-only Markdown).
- [Retained run JSON](../../outputs/preservation/flowers102_dinov2_56122874_20261016/retained/run1/run/).
- [Complete output archive](../../outputs/preservation/flowers102_dinov2_56122874_20261016/results-final1.tar.gz).
- [Mac receipt](../../outputs/preservation/flowers102_dinov2_56122874_20261016/mac-readback.json)
  and [Stop evidence](../../outputs/preservation/flowers102_dinov2_56122874_20261016/provider-stop.json).
- [Local JSON-check source](../../outputs/flowers102/dinov2_56122874_20261016/verify_report_json.py)
  and [readback](../../outputs/flowers102/dinov2_56122874_20261016/report-json-readback.json).
- [Actual execution history](../../outputs/research_notes/2026-10-16_flowers102_dinov2_execution.md).

## 10. Attribution, limits and next handoff

[DINOv2](https://arxiv.org/pdf/2304.07193) and its [official release](https://github.com/facebookresearch/dinov2)
supply the representation. [SimCLR Appendix B.8](https://arxiv.org/pdf/2002.05709)
documents frozen-feature transfer evaluation; this train-only fit/validation
report is not an exact reproduction of its refit/test protocol. Published
Flowers results motivate the approach, not an expected-gain calculation.
DINOv2 curation used Flowers training images for pretraining-data retrieval;
broad pretraining is not learning a representation from 1,020 labels alone.

This result supports a stronger development recognizer and prospective teacher,
not a new classifier algorithm, protected-test success, distillation gain,
calibrated real-world reliability or finished FYP. Original Compact, previous
negative studies and tomato demo stay unchanged. No automatic promotion,
follow-on study or test release.

Rubric relevance: baseline strength, implementation depth, reproducibility,
critical evaluation and attribution. Main performed source/result self-review;
human academic and submission review remains required. This handoff adds the
methods/findings, receipts and JSON check and updates project records without
changing sealed scientific source. Next handoff is review of these measured
results before defining a separate student-transfer study.
