# Flowers 102: a frozen DINOv2 recognizer before distillation

15 October 2026 · Stage 1 design for review · Not implemented or run

**16 October update:** Initiator approved this design with “Yes, go ahead.”
Implementation, generated tests, B/14 byte admission and the portable kit are
now complete; actual GPU execution remains unrun. See
[verified readiness](FLOWERS102_DINOV2_READINESS.md). The original design wording
below is retained as the preimplementation contract, not the latest status.

## Decision

Treat original Compact as the baseline to beat, not an architecture restriction.
Build one alternative recognizer: **generic pretrained DINOv2 ViT-B/14 → one
102-class regularized linear classifier**. Preserve the existing tomato demo
and all prior studies. Coverage and soft fusion remain closed.

The Initiator supplies this direction and the two-stage strategy. This document
makes Stage 1 concrete. It proposes the preprocessing details, seven-value
regularization grid, solver/selection rules and measurement contract below;
those details have not been fitted or selected using candidate results.
Review precedes implementation. No paid-compute authority is inferred from
accepting a model design, and old rental windows do not reopen.

Alternatives considered:

1. **Frozen DINOv2-B/14 + linear head — selected direction:** changes the
   representation with a modest downstream fitting task and inspectable outputs.
2. **Fine-tune DINOv2 immediately:** larger optimization and compute scope;
   unnecessary before measuring the frozen representation.
3. **Start student distillation immediately:** premature without a locally
   demonstrated useful teacher. Deferred, not bundled into Stage 1.

## 1. Published evidence checked against primary sources

The DINOv2 paper's Table 8 reports Flowers results of **99.6% / 99.6% / 99.7%**
for frozen ViT-S/14, ViT-B/14 and ViT-L/14 features with linear classifiers.
Section 7.2 identifies logistic regression on precomputed features following
the SimCLR transfer protocol. These are published transfer results, **not
LeafLab measurements or forecasts**. [Oquab et al., DINOv2](https://arxiv.org/pdf/2304.07193).

The cited SimCLR protocol uses validation to select regularization, then refits
on training plus validation for test reporting; Flowers uses mean per-class
accuracy. Its transfer implementation specifies a 224-pixel short-side resize
and center crop and a much larger regularization search. Our train-only,
448-pixel development experiment below is not an exact reproduction.
[Chen et al., Appendix B.8](https://arxiv.org/pdf/2002.05709).

The DINOv3 report uses 448-square inputs for patch-size-14 models in its
frozen-feature evaluation, including short-side resizing followed by a central
square crop. This supports 448 as a documented operating point, not a claim
that it reproduces the original DINOv2 Flowers table.
[Siméoni et al., Appendix D.7](https://arxiv.org/html/2508.10104v1).

The official release provides a generic, non-register ViT-B/14 with roughly
86 million parameters and 768-dimensional features. Use the backbone, **not
its ImageNet classifier or a third-party Flowers-trained head**.
[Official release](https://github.com/facebookresearch/dinov2),
[model card](https://github.com/facebookresearch/dinov2/blob/main/MODEL_CARD.md).

Pretraining caveat: DINOv2 Table 15 lists Flowers' 1,020 training images as a
retrieval source for pretraining-data curation. It is not an encoder trained
only on our ten labeled photographs per class. A comparison changes architecture,
pretraining and input processing together; it cannot isolate an architecture-only
or novel-algorithm effect. [DINOv2 data construction](https://arxiv.org/pdf/2304.07193).

## 2. Exact recognizer and inputs

| Component | Proposed fixed treatment |
| --- | --- |
| Encoder | Official generic `dinov2_vitb14`, no register tokens |
| Encoder optimization | None; evaluation mode, gradients disabled throughout |
| Image view | EXIF-corrected RGB; preserve aspect ratio; resize shorter side to 448; center crop 448 × 448 |
| Resampling | torchvision bicubic resize, antialias enabled; pinned implementation/version |
| Pixel normalization | Float32 RGB /255; mean (0.485,0.456,0.406), SD (0.229,0.224,0.225) |
| Feature | `forward_features(...)["x_norm_clstoken"]`, 768 values |
| Feature normalization | Encoder's final LayerNorm only; no added L2 normalization, PCA or fitted scaler |
| Head | `W x + b`, 102 outputs; 78,438 fitted parameters including bias |
| Deployment prediction | One view, one encoder pass, one linear head, deterministic first-index argmax |

The term “normalized CLS” means the official final LayerNorm output, not an
unspecified additional normalization. No concatenated intermediate layers,
patch pooling, crop-pair search, router, reference voting or language model.

Reuse the admitted Flowers manifest and original image hashes. Include only
the official **1,020 train + 1,020 validation** records, ten images per class
in each split. Exclude every protected test payload from the run package.
No new task photographs, train/validation relabeling or test access.

Extract features once for these 2,040 unique images and retain them with IDs,
labels, image hashes, source/model/preprocessing identities and split. Feature
extraction must not receive labels as input to the encoder. Validation features
are for classifier assessment/selection, not backbone fitting or an unlabeled
teacher/student training pool.

## 3. Linear-classifier development budget

Train all seven candidates on **training features and training labels only**.
Use the objective

`mean_train[-log softmax(W x + b)[y]] + (lambda / 2) * sum(W**2)`.

Bias is not penalized. Equal class weights match the balanced training set.
The objective definition avoids ambiguity between summed and mean losses or
library-specific meanings of an inverse regularization parameter.

**Declared lambda grid:** `1e-6, 1e-5, 1e-4, 1e-3, 1e-2, 1e-1, 1`.

Fit each candidate from zero using float64 L-BFGS with analytic gradients and
stable log-sum-exp; use the existing SciPy implementation, with no new optimizer
dependency. Proposed settings: `maxiter=2000`, `maxfun=10000`, `ftol=1e-12`,
`gtol=1e-7`, `maxls=50`. No arbitrary weight bound or early stopping based on
validation outcomes.

A numerical iteration/evaluation limit can receive **one explicitly recorded
continuation from the same coefficients with the same objective/settings and
the same maximum budget**, without changing lambda. That is convergence work,
not another candidate or validation-driven restart. Non-finite inputs, source
conflicts or other numerical failures must be diagnosed and preserved; do not
quietly drop that candidate and call the grid complete. No automatic solver,
feature, resolution, tolerance or grid expansion.

After all seven fits converge, select by:

1. Highest validation correct count.
2. Lowest validation NLL on an exact accuracy tie.
3. Largest lambda on an exact tie in both quantities.

Retain every candidate's coefficients, convergence evidence and train/validation
predictions, not just the winner. No extra “seed” replicates of the same
deterministic fitting problem and no training-plus-validation refit in Stage 1.
The selected validation result is explicitly **development-selected**, not an
out-of-fold or untouched evaluation estimate.

## 4. Comparison and interpretation

Compare the one selected DINO recognizer against **each** retained original
Compact checkpoint from the coverage run, using exact image/hash/label joins:

| Compact seed | Selected epoch | Correct / 1,020 | Validation accuracy |
| --- | ---: | ---: | ---: |
| 17 | 19 | 883 | 86.5686% |
| 29 | 16 | 902 | **88.4314%** |
| 43 | 10 | 881 | 86.3725% |
| Mean | — | — | 87.1242% |

Primary reporting: DINO accuracy and macro recall, paired corrected/regressed
case counts and net change against all three. Explicitly emphasize the comparison
with the **strongest observed Compact, seed 29**, rather than only the mean.
Also retain per-class recall, full confusion matrices, all probabilities,
NLL/Brier and the complete regularization selection curve. No artificial
three-seed DINO mean or pooling of the same photos as independent samples.

Compact selected among 20 epochs per seed; DINO selects among seven head fits.
Both use the same validation population but **not identical selection budgets**.
Pretraining, parameter count, input resolution and number of views also differ.
This is a practical system comparison, not a matched architectural ablation.

An accuracy gain above 88.4314% is an observed development improvement over the
strongest retained Compact. Report the actual magnitude and class-level losses;
do not invent a significance claim or preannounce a target such as 99.6%.
Whether that advantage is large enough to justify teacher/student work is a
human decision from the complete accuracy–cost results, not an automatic launch.
If no clear advantage appears, report it without opening another sweep.

## 5. Runtime, reuse and cost measurement

Existing source for DINOv2 is already retained at author revision
`7764ea0f912e53c92e82eb78a2a1631e92725fc8`; its model implementation includes
`vit_base` and the final normalized CLS output. Reuse verified author source,
the Flowers train/validation package and existing audit/backup patterns where
appropriate. Do **not** reuse the tomato-adapted weights or three-class head.
The admitted local base weight is ViT-S/14, not the required ViT-B/14; substituting
it silently is forbidden. ViT-B weight acquisition/admission remains preparation
work, not completed evidence.

The official weight route is the backbone link in the author repository:
`https://dl.fbaipublicfiles.com/dinov2/dinov2_vitb14/dinov2_vitb14_pretrain.pth`.
Before execution, retain its actual size/SHA-256, source revision, model card and
license notice in a separate B/14 admission. Reuse byte-identical admitted assets
if available. An unversioned `torch.hub` pull during execution is not the plan.
No asset was downloaded during this design turn.

Proposed extraction: float32 encoder/inference mode, TF32 disabled, pinned
PyTorch scaled-dot-product-attention path without an xFormers installation,
batch 16, up to four data-loader workers and two framework CPU threads. An
OOM may receive one logged batch-only reduction to eight without changing
precision, inputs or weights. Preserve valid completed feature rows; avoid
rerunning all images or changing the scientific recipe to conceal a failure.
Actual throughput and peak memory must be observed before extrapolating timing.

Keep all real feature extraction, model/tensor readback and classifier fitting
on the authorized Linux host. Mac work remains code/generated fixtures, JSON
reporting and byte-storage custody; no real image/model execution is needed.

Measure GPU batch-one recognizer latency for **DINO and each retained Compact**
on the same host: a fixed label-independent set of the first 100 sorted training
IDs, ten warm-up examples then one timed pass, CUDA synchronization and identical
timing boundaries. Report p50/p95 forward latency, separately timed image
decode/preprocess plus inference, and peak allocated/reserved GPU memory.
Model load time is separate. Use each system's actual inference inputs (one
448 view versus ten 224 views); no accuracy-driven timing sample or model change.
These finite timing passes are measurement, not repeat training or a new search.

No claim that DINO is faster follows from “one view.” Same-host timings are
required; if unavailable, report the cost comparison missing rather than use
historical fit-duration numbers as inference latency.

Fresh instance identity, fixed spend/deadline authority and independent remote
process guards are still needed for any paid execution. A source-ready package
does not authorize Start/rental/purchase. Preserve unique features, heads,
predictions, sources, logs and receipts on the Mac; verify every file count,
size and hash before notifying exact inventory/destination and stopping the
authorized instance. Do not keep a GPU running for local report writing.

## 6. Implementation acceptance and deliverables

The intended source is an isolated Flowers DINO module in the existing worktree;
do not edit original Compact or the tomato demo. The package should expose one
bounded workflow: admit inputs/assets → extract/cache → fit seven heads → select
and compare → measure → audit/export. Extraction/cache, classifier and reporting
must be independently testable and restart-aware without duplicate scientific fits.

Before the paid run, generated tests must cover preprocessing shape/EXIF rules,
102-class label mapping, train-only objective/gradients, complete candidate
accounting, deterministic selection/ties, validation-label changes not affecting
fitted coefficients, cache/provenance rejection, exact baseline joins and failure
preservation. Validate the remote tensor/model interface on the authorized host,
not by claiming generated tests establish real compatibility or accuracy.

Deliverables after execution: the trained 102-class head and complete inference
recipe; train/validation feature cache; all seven candidate records; selected
validation predictions; paired/per-class comparisons; actual latency/memory;
an independently checked result inventory; full Markdown findings and methods.
Keep failure and numerical-continuation history visible if either occurs.

Current checklist:

- [x] Review local baseline, closed soft-fusion evidence and original sources.
- [x] Verify published task evidence and distinguish its evaluation protocol.
- [x] Specify Stage 1 without implementing or launching Stage 2.
- [x] Human review of these concrete fitting/selection/measurement choices.
- [x] Implement, generated-test and seal the source/run package and B/14 asset admission.
- [ ] Fresh bounded GPU authority and real execution, audit and preservation.

## 7. Stage 2 is a separate research proposal, not a promised contribution

If Stage 1 establishes useful local teacher performance, the later comparison
should separate supervised small-model training, ordinary output distillation,
ordinary view-matched distillation and the proposed cross-view discrimination
transfer. Student cost, image access, augmentation and optimization-selection
budget must be matched; all distillation controls must receive equivalent
teacher-view information. Training initially uses official training images only.

The same-view control must distinguish “teacher information for each view” from
the added relation/difference objective. A stronger whole-image teacher does not
by itself prove its crop predictions are useful targets. No exact new loss,
teacher-crop cache or student run is specified or authorized here.

Distillation is established work. LEAD (ICCV 2025) is a related **unsupervised,
LLM/VLM-assisted** fine-grained distillation framework, not evidence that this
specific supervised cross-view candidate is new or effective. A later novelty
review must go beyond that one citation and include view/relational distillation.
[Dong et al., official paper page](https://openaccess.thecvf.com/content/ICCV2025/html/Dong_LLM-assisted_Entropy-based_Adaptive_Distillation_for_Unsupervised_Fine-grained_Visual_Representation_Learning_ICCV_2025_paper.html).

## 8. Provenance, limits and handoff

Local evidence: [Compact methods](FLOWERS102_COVERAGE_METHODS.md),
[closed soft-fusion findings](FLOWERS102_SOFT_FUSION_FINDINGS.md), existing
DINO source admission and retained original validation prediction JSON.
Existing duplicate/candidate-overlap limitations remain; no prolonged new-data
search or post-result split repair is proposed. A final test needs a separately
frozen selection and overlap/sensitivity policy before outcomes are opened.

Rubric impact: stronger baseline selection, competent model development,
reproducibility, practical cost comparison and cautious attribution. No local
DINO Flowers result, improved teacher, novel algorithm or finished-FYP claim.

Main self-review: representation/normalization, objective scale, seven-candidate
budget, label boundary, strongest baseline, selection exposure, operational
limits and Stage 2 deferral are explicit. Existing owners remain on hold; no
replacement team or independent-person review is claimed.

Files changed this turn: this proposed specification and additive project
status/decision/next-action/contribution/weekly/owner records only. No experiment
source, data, checkpoint, demo or provider state changed; no commit/push.

Next handoff: review this Stage 1 design, then source preparation. The design
skill's approval checkpoint is why this turn does not silently implement a new
fitting recipe or launch paid compute. **This is a reviewed direction, not yet
a runnable or GPU-ready package.**
