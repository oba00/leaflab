# Phase II proposal review: Learning Which Views Teach

17 October 2026 · Main Supervisor · Research design review

## Decision and current status

The proposed direction is worth developing: test whether a training-only policy can select teacher-supervised view sets that improve a student's subsequent recognition. Preserve the completed Flowers study as Phase I and its measured contribution to the project. Its results do not establish algorithmic originality, and the proposed Phase II method has no measured result yet.

This review accepts the ambitious research question while identifying the work needed to turn it into a defensible experiment. Full-backbone training, a 200-epoch main schedule, Compact and a larger student, and additional fine-grained datasets are reasonable proposed components. Their value depends on matched controls and a specified learning rule. The 400-epoch extension and larger accelerator configurations remain contingent on development evidence and profiling.

**The immediate milestone is a precise, generated-testable teaching-policy design. This document is a review and proposed design direction, not a runnable package or an execution release.** No dataset/model acquisition, real-image processing, native model work, GPU operation, new rental or scientific run occurred in this review.

Source proposal: the Initiator's [pasted Phase II recommendation](/Users/virayatta/.codex/attachments/cc4d021a-6211-4987-a43d-34c8c4755339/Pasted%20text.txt). The current assessment incorporates the completed [research review](FLOWERS102_RESEARCH_REVIEW.md) and direct primary-source checks listed below. Main remains accountable; persistent A/B/C remain on hold.

## 1. Phase I is complete and remains intact

| Final-test condition | Mean macro recall (%) | Mean overall accuracy (%) |
| --- | ---: | ---: |
| A — ordinary distillation | 86.8187 | 84.8322 |
| B — view-matched distillation | 91.2143 | 88.9792 |
| C — relative transfer | 91.6900 | 89.4292 |
| D — disrupted relative control | 91.5136 | 89.3804 |

C−B is +0.4756 macro-recall percentage points, with the frozen 98.75% conditional interval [+0.1001, +0.8439]. C−D is +0.1764 points, with interval [−0.0692, +0.4194]; the pairing-specific explanation remains unresolved. These are completed results, not a reason to adjust the control until a desired outcome appears. All seeds, harms and overlap populations remain in the [final findings](FLOWERS102_FINAL_TEST_FINDINGS.md), [methods](FLOWERS102_FINAL_TEST_METHODS.md) and [classes](FLOWERS102_FINAL_TEST_CLASSES.md).

Flowers' test is now exposed. Phase II results on that population would be exploratory extensions. Changing the training scheme does not make the same test untouched again.

## 2. The most important changes to the proposal

| Issue | Review finding | Required design response |
| --- | --- | --- |
| Novelty | Learning from student feedback and post-update performance is established; the proposal omits a particularly close augmentation method | Include MetaAugment and compare actual optimization, information and selection rules |
| Set complementarity | The proposed one-step SGD utility is additive across independent view losses at leading order | Compare an additive predictor with a set-interaction predictor under the same feedback and search budget |
| Probe meaning | Different photographs in the current episode may already have trained both teacher and student | Describe rotating Q as training feedback, never as independent generalization evidence |
| Credit assignment | A utility measured after changing all view sets in a minibatch is a joint minibatch outcome | Do not label every individual image's selected set with that outcome as if its isolated utility had been observed |
| Probe contamination | Temporary forwards can alter buffers, random streams and optimizer state without changing parameter values | Fork and verify the full relevant state, not only model weights |
| Teacher transfer | A Flowers classifier cannot provide Aircraft or CUB class targets | Fit and validate a separate task head using each task's allowed training population |
| Stronger training | A longer schedule and full-backbone updates may explain a gain on their own | Train principal controls under the same recipe and give them comparable selection opportunities |
| Dataset confirmation | CUB lacks an official validation split; public test labels may ship in the download | Freeze development partitions and enforce label access in the actual package |
| Resource needs | Candidate scoring and temporary updates can dominate cost; 80 GB is not an established minimum | Measure the complete loop, then choose hardware and execution bounds |

## 3. Closest literature and what it actually changes

This is a focused primary-source check, not an exhaustive novelty certification. No claim that a matching method cannot exist follows from this search.

| Source | Verified overlap | Consequence for this proposal |
| --- | --- | --- |
| [Learning to Teach, ICLR 2018](https://www.microsoft.com/en-us/research/publication/learning-to-teach/) | A teaching strategy uses learner feedback to choose how to teach | Student-conditioned teaching is an established umbrella |
| [Learning to Reweight Examples, ICML 2018](https://proceedings.mlr.press/v80/ren18a/ren18a.pdf) | Example weighting uses the effect of a temporary learning step on a separate labeled batch; the analysis connects this to gradient directions | The utility's first-order form needs comparison with gradient-based weighting |
| [MetaAugment, AAAI 2021](https://arxiv.org/pdf/2012.12076) | Sample-aware augmentation weights are learned through temporary learner updates and performance on another batch; a sampler evolves with the policy | Add this missing close comparator. A frozen teacher and discrete crop sets are differences to test, not sufficient novelty by themselves |
| [MetaDistil, ACL 2022](https://aclanthology.org/2022.acl-long.485.pdf) | A copied student is updated and evaluated on a quiz set to adapt its teacher | Here the proposed controller changes view selection while the teacher stays frozen. The temporary-update/quiz idea already exists |
| [TeachAugment, CVPR 2022](https://arxiv.org/abs/2202.12513) | Augmentations challenge the learner while remaining recognizable to a teacher | Teacher-constrained difficulty is a relevant simpler selection signal |
| [Scale Decoupled Distillation, CVPR 2024](https://arxiv.org/html/2403.13512v1) | Local/global logit transfer distinguishes consistent and complementary knowledge | It is a relevant distillation control; its local outputs cannot automatically be treated as our independently encoded crops |
| [TGDA, 2025 preprint](https://arxiv.org/html/2507.12157v1) | A specialized teacher's part-attention augmentation supports distillation of students trained from scratch; reported student training uses 800 epochs | A generic frozen DINO teacher lacks that trained part-attention component. A common-teacher adaptation must be labeled and its differences disclosed |

Inspection depth: MetaAugment's method and Algorithm 1, Ren et al.'s one-step formulation, MetaDistil's method/quiz-set discussion, and the SDD/TGDA method text were inspected. TeachAugment's abstract and [author repository](https://github.com/DensoITLab/TeachAugment), plus the Learning to Teach author publication record, support the narrower descriptions above. Some direct CVF requests failed; accessible author/arXiv versions were used. No repository implementation was run or verified.

MetaDistil explicitly reserves its quiz population from direct student training. Rotating teaching/probe roles is therefore a substantive departure from that implementation. It can use the training labels legitimately, but it should be assessed for weak or memorized feedback rather than presented as the same independence guarantee.

The candidate claim should be specific: **does modeling interactions among selected teaching views improve recognition beyond an additive policy that receives the same learner state and learning-progress feedback?** A positive result would still require a broader equation-and-code comparison before an originality claim.

## 4. A mathematical issue to settle before scaling

This section is Main's analytical derivation from the proposed equation; it is not a new empirical result or a claim copied from a paper.

Write the supervised loss as H and a fixed-size selected-view loss as:

\[
K_S(\theta)=\frac1k\sum_{j\in S}\ell_j(\theta),\qquad
g_S=\nabla H(\theta)+\frac{\lambda}{k}\sum_{j\in S}\nabla\ell_j(\theta).
\]

For the proposal's plain one-step update, \(\theta'_S=\theta-\eta g_S\). Using a common random-set reference R:

\[
U(S)=L_Q(\theta-\eta g_R)-L_Q(\theta-\eta g_S).
\]

With smooth loss, fixed state, fixed Q, fixed k and view gradients that do not themselves depend on the other selected views, a first-order expansion gives:

\[
U(S)=\eta\nabla L_Q(\theta)^\top(g_S-g_R)+O(\eta^2).
\]

The supervised gradient cancels. Consequently the set-dependent leading term is:

\[
\frac{\eta\lambda}{k}\sum_{j\in S}
\nabla L_Q(\theta)^\top\nabla\ell_j(\theta).
\]

At this approximation, selecting the best k views reduces to selecting their individual gradient-alignment scores. Calling the selector a set encoder does not change this objective.

Genuine interactions can enter at higher order:

\[
U(S)=\eta g_Q^\top(g_S-g_R)
+\frac{\eta^2}{2}
\left(g_R^\top H_Qg_R-g_S^\top H_Qg_S\right)
+O(\eta^3).
\]

The quadratic term contains cross-view contributions. Their existence does not establish positive complementarity, a useful signal above noise, or improved final recognition. Multiple update steps, joint forward operations and adaptive optimizer dynamics can also change the structure.

The derivation has limits. It assumes an additive view loss with fixed normalization and no set-dependent BatchNorm or other coupled forward behavior. AdamW's update map is not the stated SGD step. If the real learner uses AdamW, measure utility using a fork of its actual state and update map; treat the SGD derivation as a diagnostic approximation. Do not enlarge the virtual step merely to manufacture detectable interactions.

The random reference is constant across candidate sets within one episode. It helps interpretation and paired measurement but does not by itself change the ordering of those sets. Use the same reference outcome and common random choices for all sets compared within the episode.

## 5. A concrete first design to develop

### What the first version should predict

Use a utility predictor trained on bounded temporary-update observations. This avoids making a long differentiable optimization trajectory the first implementation dependency.

Three implementation routes were considered:

| Route | Advantage | Main cost or limitation |
| --- | --- | --- |
| Utility regression from temporary updates — recommended first | Explicit observed targets; finite-state replay is inspectable; candidate sets are discrete | Noisy and potentially stale labels; must control search and feedback cost |
| Differentiation through temporary updates | Direct optimization of the post-update loss | Higher memory cost, sensitive state handling and possible mismatch between relaxed and discrete selection |
| Bandit or reinforcement-learning policy | Can represent sequential choices and delayed feedback | Higher variance and difficult attribution with a small labeled population |

The first comparison uses two predictors trained on exactly the same recorded episodes:

\[
\hat U_{\mathrm{add}}(S,z)=b(z)+\frac1k\sum_{j\in S}a_\phi(x_j,z)
\]

and

\[
\hat U_{\mathrm{set}}(S,z)=
\hat U_{\mathrm{add}}(S,z)
+\frac{2}{k(k-1)}\sum_{i<j;\,i,j\in S}
h_\psi(x_i,x_j,z).
\]

Here \(x_j\) contains view geometry and permitted teacher/student descriptors; z summarizes the current learner and teaching episode. The interaction term is symmetric in its two views. This is an interpretable pairwise candidate, not a new algorithm claim or a promise that pairwise interactions suffice.

Give the additive control a comparable parameter/tuning budget. Both predictors receive the same information, targets and candidate-set menu. Otherwise a difference can arise from capacity, feedback volume or search rather than interaction modeling. Measure ranking quality on held-out training episodes and actual recognition on development data; predictor regression accuracy alone is insufficient.

### Views and deployment

A proposed engineering starting point is 16 candidate detail views and k=4 selected details per photograph, plus the ordinary overview. These numbers are draft implementation choices, not frozen scientific settings. There are 1,820 possible four-view sets; a bounded common menu avoids requiring all 1,820 virtual updates.

Use the same automatically generated pool and candidate distribution for the random, additive and interaction-policy controls. Include context-preserving regions and random positions/scales. Define crop coordinates, clipping, interpolation, orientation and random seeds before any real run.

Keep Compact's ten-view recognition path and hard-label objective fixed within the new comparison. Selected candidate views supply an additional training loss through shared student parameters. This makes the intended unchanged deployment cost concrete. It also means recognition views and selected teaching views both cost training work and must be counted.

The historical nine-detail relative recipe remains a separate reference. If adapted to four selected details under the new recipe, label that as an adaptation. Do not call it an exact rerun or imply its information and compute match a historical nine-detail implementation.

### One feedback episode

1. Select teaching photographs M and group-disjoint probe photographs Q from the permitted training pool.
2. Generate candidate views and obtain their actual frozen-teacher outputs. Match teacher/student geometry; do not substitute the whole-image target.
3. Snapshot the live student's parameters, buffers, optimizer, scheduler, mixed-precision scaler and random state.
4. For an initial unambiguous target, vary one anchor photograph's selected set while holding the other teaching photographs and their views fixed. Every compared fork starts from the same snapshot.
5. Run one declared temporary update per candidate/reference set and score Q with a fixed inference procedure.
6. Record the difference in Q loss, its episode identity and complete cost. The target belongs to that anchor set conditional on the fixed teaching batch.
7. Train the additive and interaction predictors from the same episode records. Retain random exploration so the predictor cannot collect labels only for sets it already favors.
8. Perform the one real student update under the declared selection rule. Discard temporary branches and verify that they did not mutate live state.

Changing every image's set simultaneously instead yields a joint minibatch target. That is another valid formulation, but it cannot be silently assigned to individual sets. The implementation must choose and test one unit of credit.

The policy must use information available before the temporary outcome it predicts. No current Q labels, Q logits or measured utility may be handed to the selector as if they were deployable selection inputs. Q labels supervise the controller; they are part of training.

Rotating roles preserves access to scarce training images, but an image excluded from this update may have influenced earlier updates and the teacher head. This is a within-training learning-progress surrogate. Report this limitation explicitly.

## 6. The comparison that would resolve the research question

The proposed long-training baselines should be competent before interpreting a curriculum gain. Full-backbone optimization and a 200-epoch schedule can be used consistently across the main study; optimizer, warm-up, decay, augmentation and checkpoint selection need a finite, shared development budget. The current 20-epoch historical result remains a separate reference.

The minimum principal method family is:

| Condition | Purpose |
| --- | --- |
| Strong supervised student | Establish what the new student recipe achieves without teacher supervision |
| Strong ordinary KD | Measure standard teacher transfer under that recipe |
| Random-view matched KD | Isolate the benefit of access to the new view distribution |
| Additive utility policy | Learn individual-view usefulness using the same episode feedback |
| Interaction utility policy | Test whether modeling joint usefulness adds value |

Retain the existing relative-transfer recipe as a historical and, where feasible, explicitly adapted control. Include a relevant published augmentation/local-distillation comparison after its information and architecture interfaces are mapped. An adaptation must not inherit a published result or a reproduction claim.

Mechanism comparisons should include teacher-only selection, difficulty-based selection, learner-state removal or carefully disrupted state association, and a fixed curriculum replay. These may be restricted to a declared development subset. Compare the interaction policy against the additive policy first; if it fails there, the set-specific claim has failed even if both improve over random views.

Two cost comparisons answer different questions:

- Match real student updates, labeled population, selected views, augmentation access and checkpoint opportunities.
- Match measured total training cost, including teacher candidate inference, all student candidate-scoring forwards, temporary updates, Q evaluations, controller fitting and search. Allow an ordinary distillation comparator useful additional training within that budget.

Candidate policies must also share feedback and search budgets. A budget comparison must not silently omit teacher-head fitting, preprocessing, tuning or failed attempts. Record these separately so both marginal and complete research costs remain visible.

Use all declared seeds; do not replace failed seeds. Publish harms and class-level changes. A conditional photograph bootstrap for three fixed checkpoints does not capture all training and controller variability. Phase II must predeclare its seed-level reporting, primary contrasts, multiplicity treatment and any practical-effect threshold before outcome evaluation. Do not inherit Phase I's acceptance rule without checking whether it answers the new question.

## 7. Dataset and architecture expansion

**Flowers:** development and historical comparison. Its 1,020 training images remain the source of teacher-head fitting, student learning and rotating probe feedback in the proposed limited-label setup. Official validation can select declared settings; it cannot supply continual controller targets while retaining that evaluation role.

**Aircraft:** a useful proposed first external task. The [official source](https://www.robots.ox.ac.uk/~vgg/data/fgvc-aircraft/) specifies non-commercial research use, separate development/test metadata, mean class accuracy and removal of the bottom 20-pixel copyright banner. Use class labels only in the main comparison; do not silently add boxes. The older page's category/count description must be reconciled with the actual chosen release and [maintained loader](https://docs.pytorch.org/vision/stable/generated/torchvision.datasets.FGVCAircraft.html) during admission. No files or counts have been locally admitted in this review.

**CUB-200-2011:** proposed replication after the method is stable. The [official page](https://www.vision.caltech.edu/datasets/cub_200_2011/) declares 200 categories and 11,788 images, research/educational restrictions and potential ImageNet overlap. The [maintained dataset catalog](https://tensorflow.google.cn/datasets/catalog/caltech_birds2011) lists 5,994 train and 5,794 test images. Reserve a documented, class-stratified, group-aware development subset inside training; there is no official validation population in that split. Both controller teaching and probe episodes must exclude this reserved development subset. Part/attribute/box annotations are excluded from principal training and selection.

For both new tasks, verify bytes, splits, duplicates and known groups; document remaining unknown subjects and pretraining exposure. Shipping public test labels in an archive does not justify loading them into development. Each task requires a properly fitted task-specific teacher head and measured teacher usefulness. The Flowers head is not transferable across label spaces.

**Students:** retain Compact as the small deployment track. ConvNeXt-Tiny is a plausible second family: [Torchvision documents](https://docs.pytorch.org/vision/stable/models/generated/torchvision.models.convnext_tiny.html) 28,589,128 parameters for its standard classifier. The task-specific head changes this count. Fix the larger student's inference procedure within its own comparisons. Cross-family gains are broader system evidence, not an isolated policy effect.

Benchmark replication and policy transfer are separate claims. Retraining a controller on Aircraft and CUB tests whether the learning procedure works there; using the same frozen Flowers-trained controller without adaptation would test a stronger transfer claim and needs a separately defined compatible interface.

Freeze the external-task protocol before test outcomes. If an Aircraft test result changes the method, that result becomes development evidence for the revised version; a subsequently untouched population is required for new confirmation. Do not retune between two test datasets and describe both as confirmation of one unchanged design.

## 8. Compute: keep the ambition, measure the implementation

The proposal's arithmetic is correct: 1,020 × 200 × 16 = 3,264,000 candidate teacher-view evaluations per fit if all 16 are refreshed for every photograph every epoch. These are repeated transformed observations, not independent images. They exclude the overview if it is evaluated separately.

At batch size 12, a full 1,020-image pass is 85 real updates; 200 epochs give 17,000 real updates, ten times the historical 1,700. Temporary updates and probe evaluations are additional. If episode sampling changes full-pass exposure, these counts no longer apply automatically.

A live student plus sequential temporary forks can use far less memory than retaining many forks or differentiating through a long trajectory. Conversely, activations and full-backbone training can dominate parameter storage. Candidate teacher inference can be chunked; caching is valid only when the exact views, transformations and teacher are unchanged.

No measured requirement for an 80-GB accelerator or two GPUs exists yet. Profile peak allocated/reserved memory and sustained complete-step time on the selected implementation before choosing a rental. Larger memory may enable useful batching but does not establish better scientific evidence.

Storage planning must include admitted source images, weights, selected/last checkpoints, optimizer/controller/random states, view recipes, logits or cache policy, episode observations, predictions, logs and preservation copies. Avoid retaining every intermediate crop or activation. The prior 50-GB rental capacity is not a verified Phase II requirement or guarantee.

## 9. Completion criteria for the next preparation milestone

The next source-design milestone should deliver a separate versioned specification and implementation plan with these acceptance checks:

- One chosen update rule, unit of credit, candidate distribution, k, feedback cadence and controller objective.
- A train-only access contract for teaching, probes and task teacher heads; official development/test roles explicit.
- Generated checks for state rollback, common random comparisons, distinct image/group sets, crop correspondence, no forbidden split access and exact work accounting.
- A synthetic additive-utility case in which the interaction model has no artificial informational advantage, plus an interaction case that the additive family cannot express.
- One declared failure rule for noisy/unpredictive utility or no interaction-policy advantage; no automatic 400-epoch rescue.
- A fair matched-feedback additive control and equal-cost ordinary distillation comparison.
- Separate readiness statements for source correctness, real-input admission, native fit/profile and final evaluation. Generated success cannot establish recognition quality.
- Exact run inventory and bounded preservation/shutdown procedure only after profiling supplies useful resource estimates.

The first scientific pilot should resolve utility quality and additive-versus-interaction performance on development data. Broader architecture/dataset replication follows that result. This sequence retains the proposed programme's ambition while making each additional run answer a defined question.

## 10. Evidence, provenance and handoff

**Evidence:** Phase I numbers above are transcribed from the completed audited reports; no new predictions were generated. External descriptions are limited to the cited primary sources accessed on 17 October 2026. The Taylor expansion and proposed controls are Main's analysis, not a peer-reviewed novelty result.

**Assumptions and limits:** candidate teacher quality on new crops/tasks, policy utility predictability, interaction value, full-backbone recipe, native memory, throughput, dataset admission and final generalization remain unmeasured. Source access is not license clearance for other uses. This focused comparison does not certify originality.

**Rubric impact:** literature positioning, methodological clarity, technical reasoning, experimental validity, reproducibility and critical discussion. No grade, institutional approval, human authorship or independent-person acceptance is claimed.

**Files changed:** this new review and concise entries in current status, next actions, contribution matrix and weekly reports. Prior protocols, scientific code, models, custody records and result reports remain intact.

**Self-review:** checked numerical transcription, workload arithmetic, first-order assumptions, the distinction between rotating training probes and held-out evaluation, local links and actual source-inspection scope. This is Main self-review only.

**Next handoff:** Initiator review of this concrete Phase II direction and corrections. A/B/C remain on hold. This review does not itself launch implementation, data acquisition or paid execution. The next preparation deliverable is the specified policy/controls package; no further result is implied.

