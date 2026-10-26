# Phase II teaching-policy profile — methods and provenance

17 October 2026 · One finite native release · Companion to the [findings](PHASE_II_TEACHING_POLICY_PROFILE_FINDINGS.md)

## Question and frozen scope

The scientific candidate is whether modeling interactions among teaching views improves learning beyond an additive policy with comparable information and budgets. This run asked a narrower engineering question: can the prepared teacher/image adapter, actual-optimizer forks, controllers, state isolation, work accounting and preservation execute correctly, and what resources does that finite path consume?

The user approved the prepared profile and supplied the fresh RTX 4090 SSH endpoint. Main performed one exact-host setup, one source/input transfer, one profile release and one terminal preservation. No scientific modification, tuning, repeated native attempt, recognition evaluation, long-run training or additional acquisition was included. The earlier [profile preparation](PHASE_II_TEACHING_POLICY_PROFILE_READINESS.md), [source specification](PHASE_II_TEACHING_POLICY_SPEC.md) and [review](PHASE_II_TEACHING_POLICY_REVIEW.md) retain their original scope and attribution.

## Data, teacher and student

The cohort was fixed from metadata before image inspection: SHA256 ordering of `profile-v1:image_id`, restricted to official training records, excluding endpoints of the retained exact/near-duplicate candidate metadata. It is not class-balanced and does not prove physical-subject independence.

| Role | Image IDs |
| --- | --- |
| Teaching, 12 | 6480, 4970, 4238, 401, 7059, 5718, 1602, 3555, 5755, 3719, 6550, 6845 |
| Probe, 12 | 4059, 2927, 2901, 3440, 6989, 7113, 6335, 4851, 3101, 5431, 5670, 7803 |
| Anchor | 6480 |

Teaching and probe identities/known groups are disjoint within this profile. Probe images were permitted training-population images previously available to teacher-head fitting; probe loss is not independent task generalization. No validation/test image payloads were staged or used. Flowers remains Phase II development/history, not a new untouched confirmation dataset.

The frozen teacher is generic DINOv2 ViT-B/14 with the retained training-fitted 102-class head. The encoder and head were not trained or refitted here. Teacher features use the archived extraction path and float64 head arithmetic. Each teaching image supplies one global target plus 16 candidate targets: 204 observations total, processed in 60 calls with at most four views per call. Teacher state was digested before/after and verified unchanged; the encoder was unloaded before student trajectories.

Both students use the archived Compact constructor and MobileNetV3-Small initializer. Fresh model and AdamW objects are created separately with seed 17 and matching initial-state digests. All encoder parameters are enabled for training, while the archived model keeps BatchNorm statistics frozen. The initial shared model-state digest was `d64b6399eb22c7141dac0c4c72fc40832d371578ef584e26374ec58575b5d6cf`.

### Views and loss

Candidates are sixteen half-width, half-height windows with top-left coordinates on the Cartesian grid `{0,1/6,1/3,1/2}`. Pixels are EXIF-oriented RGB; bounds use floor on left/top and ceil on right/bottom. The same rectangle is bilinearly resized to student 224 and teacher 448. The separate global teacher input follows the archived 448 short-edge bicubic resize and center crop. Geometry is retained in `run1/geometry.json`.

The loss is ordinary final-probability-mixture distillation at temperature 4 and alpha 0.25, plus `0.25 × mean selected-view temperature-4 KL`, including the usual temperature-squared factor of 16 in that KL term. Four candidate crops per teaching photograph contribute to the latter term. Candidate logits reuse the existing detail projection/classifier; no new head, relative-transfer loss, coverage correction or fusion gate was added.

Recognition and probe scoring preserve Compact's whole-image overview plus nine detail tiles, attention, branch classifiers and equal probability mixture. Probe utility uses this ten-view recognition procedure. Candidate views add training work, not deployment views.

AdamW uses head learning rate 0.001, encoder learning rate 0.0001 and weight decay 0.0001. Computation is float32, with a constant learning rate and no scaler or scheduler. These are disclosed short-profile settings, not the final 200-epoch recipe. CUDA TF32 and cuDNN benchmarking are disabled, deterministic algorithms are enabled, and Torch CPU threads are set to two. No virtual-step learning-rate amplification was used.

## Controllers and observable interactions

Eight features per view are computed before current outcomes: crop x/y; teacher entropy; student entropy; teacher top-two margin; student probability for the teacher's top class; KL(teacher||student); and class agreement. Entropies are normalized by log(102); predictive features use temperature 1. Features are fixed across candidate sets within the episode. No selected-set attention or current probe outcome enters the additive features. The separate episode-state vector is empty in this implementation; learner dependence comes from the current student features.

For a selected set S of size k=4 and fixed feature vector x_i, the actual equal-width ridge designs are:

`Additive: [1, mean_i x_i, mean_i (x_i ⊙ x_i)]`

`Interaction: [1, mean_i x_i, mean_{i<j} (x_i ⊙ x_j)]`.

Both have 17 coefficients, an unpenalized intercept, ridge coefficient 1e-6 and the same augmented least-squares solver. The additive design remains additive in selected membership despite its nonlinear per-view terms. The pair model has symmetric product interactions. It is **not** the additive quadratic design with an extra pair block appended: equal width controls coefficient count but does not make the two function classes nested. This distinction must remain explicit in a future contribution test.

The Initiator's additive-equivalence observation is retained: a pair table `h_ij=u_i+u_j` contributes `(2/k) sum_i u_i` under mean-pair normalization. Nonzero pair coefficients alone therefore do not prove complementarity. The source checker tests complete pair tables for this equivalence; generated tests established that behavior before the native run. No learned-pair visualization is used as evidence here.

The direct fixed-cardinality contrast uses a common fixed set T of k−2 views and four distinct additional views:

`Δ = U(T∪{a,c}) + U(T∪{b,d}) − U(T∪{a,d}) − U(T∪{b,c})`.

Every additive contribution cancels. The nine-set menu contains these four sets, one distinct reference and four other distinct sets. It is constructed from the 1,820 possible four-of-sixteen combinations using seed 900+episode index. Candidates are canonical sorted IDs; score ties resolve lexicographically. The mean-pair normalization is `2/[k(k−1)]`.

Utility is `probe_NLL(after reference update) − probe_NLL(after candidate update)`. Every set uses one actual AdamW update with the copied current moments, not an SGD surrogate. One anchor's selected set changes while the remaining teaching batch and its assignments stay fixed. This defines conditional anchor credit; it is not a minibatch reward incorrectly assigned independently to every photograph.

## Episode order and complete state isolation

Each trajectory starts with three real warm-up steps, using declared random sets from seeds 800, 801 and 802. It then runs two episodes. Each measures all nine sets twice, using common-random repeat seeds 1000/1001 and 1002/1003 respectively.

Policy scores and choices are sealed before current temporary outcomes. Each committed choice is the appropriate trajectory controller's pre-outcome choice. Only after commit is the observed episode added to that trajectory's history and both diagnostic predictors refitted. Episode 0 consequently has zero prior fit episodes; episode 1 has one. No other student's observed utility is treated as this student's online feedback.

The state-fork contract preserves parameters, buffers, gradients, named parameter flags, module modes, optimizer state/defaults and relevant Python/NumPy/Torch CPU/CUDA/registered-generator random streams. Registered scheduler/scaler state is covered by the core, although both are absent in this profile. All four native state/RNG digest comparisons around temporary branches passed. Failure restoration was covered by retained generated tests, not a native failure injection in this run.

Separate offline fitting uses the same recorded episodes for both predictors. All menu rows from one complete snapshot are grouped together. Group identity derives from registered model/optimizer/flag/buffer/gradient snapshot content with learner identity removed, preventing two differently named identical learners from crossing the fit/assessment boundary. The split uses seed 43 and fraction 0.5. There are only two unique groups, one on each side; duplicated policy copies do not create independent evidence. This assessment is not a chronological forecasting test.

## Admission, timing and verification

The sealed native entry verifies Linux/CUDA, source inventory, input hashes, cohort, exact hostname/boot/GPU identity, original authority deadlines and the independent timeout parent. It refuses altered source, wrong/stale host, Mac fallback and a repeated output/release path. The approved source archive was not restaged after release.

Runtime: Python 3.11.16; torch 2.11.0+cu126; torchvision 0.26.0+cu126; NumPy 1.26.4; Pillow 12.2.0; SciPy 1.17.1; CUDA 12.6; driver 580.173.02. Runtime install/check and a generated CUDA operation passed. The source's 61 generated checks were already retained from preparation and were not rerun as a native scientific stage.

Exact target: instance 56353164, host 513356, machine 139183; hostname `199dc464d9f0`; boot `0a5d21f2-a5de-45bc-aa98-b0ad0390f148`; GPU `GPU-bbd3fbd0-97c2-f8a0-0290-d1dbb77acb1c`; RTX 4090 with 24,564 MiB reported memory; provider disk allocation 50 GB. The remote root was `/workspace/teaching_profile_56353164_20261017`.

| Event | 17 October 2026, UTC |
| --- | --- |
| Original provider start | 06:01:24.440 |
| Setup issued once | 06:07:13.622 |
| Setup complete | 06:10:53.984 |
| Sole profile release | 06:11:09.539 |
| Native complete | 06:11:31.473 |
| Supervisor clean exit / child reaped | 06:11:31.943 |
| Mac custody verification | approximately 06:17:24.947 |
| Successful single Stop response | 06:20:06.121 |
| Independent provider Exited/Stopped readback recorded | 06:22:43 |

Original research cutoff was 06:51:24.440 UTC; hard Stop was 07:01:24.440 UTC. These were Main's conservative operational ceilings, not a fabricated numerical human approval, and were never reset or extended. Setup and run had independent GNU timeout guards. Run process births and owned groups were checked; preservation verified their absence. No monitor or sleep inhibitor was needed for this completed short run.

CUDA synchronization brackets timings. The total native timer starts after imports/admission and includes input checks/preparation, teacher stage, student trajectories, offline diagnostic and output work. Each complete episode includes temporary forks, digest checks, probes, real commit and controller fitting. Output readback loads real tensors only on the remote host. The local audit uses retained JSON and hashes only.

Native artifacts include teacher logits/features, crop geometry, every menu utility/repeat/pre-score, two final student model/optimizer checkpoints and RNG records, memory/counter/timing summaries, source and all operator/setup/exit/custody receipts. Checkpoint model and optimizer equality were checked natively. The Mac independently reconstructed quartet contrasts and means from JSON, reconciled counters and identity/provenance, checked grouped-split separation and matched checkpoint bytes to native readback hashes.

## Immutable inputs and custody

| Artifact | SHA256 |
| --- | --- |
| Source archive, 142,971 bytes | `0f77b67b6c6cf996f9b9e7dc43fe852fcd4644944947f20bbee243686babf96d` |
| Source inventory | `fc39e48f7aef24374fc4096325025b9bacc4936266d546faf8a3de850457c2f3` |
| Cohort | `ad5a756327f6485eeffcae2692c466700024551cfad159da0ea8cae29cc3ab5d` |
| Input-transfer archive, 333,745,438 bytes | `f2335db18ee50bc8ac4bf0e3c33fd2cbe215796f068d3f6c9a1464d74b8dacd0` |
| MobileNet initializer | `047dcff4addef86ea5bc2eff13c9614dc11f47ab1160d0a71a25e7db994f4e1f` |
| DINO encoder weights | `0b8b82f85de91b424aded121c7e1dcc2b7bc6d0adeea651bf73a13307fad8c73` |
| Retained teacher head | `c979e1ee70ff87a0a2670ce05d5e1a19e41758c3a144adc84818f3fe4e4411ec` |
| Result archive, 25,890,700 bytes | `80683c62b8df19506b8dd968a1b04a049e05b45226a52fecd758687be35da581` |
| Result inventory | `ad5e8e44ba86b1de29307345c62ec5bef1c04eea81f8f4775f788f8d13dfb357` |

The source inventory has 73 payloads / 528,592 bytes. The input transfer has 42 already-retained files / 358,527,869 raw bytes, including only the 24 training photographs and required existing model/source/license assets. There was no new image/model acquisition. Runtime installation is distinct from acquisition of new experimental data.

Final native custody has 113 payloads / 28,729,793 bytes, with 114 archive members including inventory. The Mac verified every destination file count, size and SHA256 before the pre-Stop notification. Duplicate public inputs and disposable runtime were excluded from result custody. Teacher features and checkpoints remain stored bytes locally; no real model/image/tensor/feature execution occurred on the Mac.

The original native archive is immutable. The local closeout supplement adds reports, verification and Stop evidence without repacking or changing native outcomes. [Byte receipt](../../outputs/preservation/teaching_profile_56353164_20261017/byte-custody.json), [JSON audit](../../outputs/preservation/teaching_profile_56353164_20261017/json-audit.json), [Stop response](../../outputs/preservation/teaching_profile_56353164_20261017/stop-response.json) and [independent readback](../../outputs/preservation/teaching_profile_56353164_20261017/provider-stop-readback.json) identify their distinct checks. The failed Mac read-only API attempt and successful in-instance Stop are described in the [access note](../../outputs/preservation/teaching_profile_56353164_20261017/stop-access-note.json); only one Stop mutation was issued.

## Source map, limitations and review

Preserved scientific source is under `outputs/preservation/teaching_profile_56353164_20261017/retained/package/code/`:

- `experiments/teaching_policy/core.py`: canonical sets, menus, contrast, additive-equivalence checker, ridge designs and grouped assessment.
- `experiments/teaching_policy/episode.py`: actual optimizer update, state fork, delayed observation/commit and accounting.
- `experiments/teaching_profile/views.py`, `teacher.py`, `adapter.py`: matching geometry, frozen teacher, fixed features and counted losses/probes.
- `experiments/teaching_profile/runner.py`: separate trajectories, feedback timing and content-grouped offline diagnostic.
- `experiments/teaching_profile/contracts.py`, `native.py`, `launch.py`: data/host/source/deadline admission, finite execution, receipts and timeout.

Exact-host operators are retained under `outputs/phase_ii/profile_56353164_20261017`; they handle setup, allowlisted byte transfer, single issuance, preservation, Mac byte/JSON verification and Stop, not changes to the learned method. The complete native [inventory](../../outputs/preservation/teaching_profile_56353164_20261017/retained/RESULTS_INVENTORY.json) is the authoritative source map.

Assumptions and limits: the existing asset and label provenance is inherited, not independently re-established; known duplicate exclusions do not prove physical-subject separation or pretraining absence; fixed early snapshots do not characterize mature training; there is no native failure injection, new task, long-run cost matching or recognition measurement. Small nonzero contrasts and architecture alone do not establish meaningful interaction, complementarity or novelty. Findings preserve the unfavorable offline result and the identical online choices.

Rubric impact is implementation depth, methodological control, reproducibility and critical discussion. Attribution is preserved through the source review, including the Initiator's fixed-size contrast/additive-equivalence correction and the original Compact/DINOv2/distillation work. Files changed are execution operators/receipts, the two reports and compact project records; no frozen scientific source or Phase I result was changed. Main's combined evidence/claim self-review is not independent-person acceptance. The reporting and verification workflows were used to keep every result tied to retained evidence and distinguish implementation success from scientific benefit. Human academic review and the next study's source/protocol decision remain separate handoffs; A/B/C stay on hold.
