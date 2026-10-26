# Phase II — staged teaching-policy pilot specification

17 October 2026 · Prospective design v1 · Not a native execution release

## 1. Decision and status

The next scientific question is whether the nested interaction policy improves learning beyond competent additive, cubic-additive and random-view controls. It is not whether a pairwise predictor can be built. The [v2 source contract](PHASE_II_TEACHING_POLICY_V2_SPEC.md) implements the mathematical and measurement repairs; this document specifies the next image-training adapter/runner. That runner is **not yet implemented or admitted**. No GPU should be rented from this document alone.

Main selected the numeric engineering choices below before pilot outcomes, under the approved preparation milestone. They are proposed execution defaults, not measured optima, numeric spending approval or a claim that a full training package already exists. Freeze a versioned executable configuration implementing them before any real pilot. Any necessary change must be recorded before outcomes, not silently fitted to a favorable result.

Phase I and the finite profile remain intact. Flowers is Phase II development/history, including its already-exposed Phase I test. The pilot uses only the official 1,020 train photographs for learning/feedback and the 1,020 validation photographs for declared recognition readouts. The 6,149 test photographs are excluded. No Aircraft/CUB acquisition, second student, new mechanism or automatic 200/400-epoch extension is included.

## 2. One four-arm study

| Arm | Selected-teaching-view policy | Purpose |
| --- | --- | --- |
| R | Seeded uniform draw from the same nine-set menu | Competent random-view matched distillation |
| A | Scaled `[1,m,q]`, 17 coefficients | Additive reference |
| I | Scaled `[1,m,q,p]`, 25 coefficients | Nested interaction candidate |
| C | Scaled `[1,m,q,mean(x³)]`, 25 coefficients | Extra additive flexibility, not equal expressive power |

Use seeds 17, 29 and 43: 12 separate student trajectories, no ensembles. Match initial weights, epoch order, candidate pools, augmentation draws, menu generation and optimization schedule by seed. Do not replace failed seeds. Independent student states and optimizer moments remain independent after choices diverge; never reuse another student's utility as an observed label for the current student.

The coefficient count is not the capacity claim. Report numerical rank, nullity and conditioning of every controller fit. In particular binary agreement produces redundant polynomial columns. Zero pair coefficients embed A exactly in I; `p=(4m²−q)/3` makes I a restricted quadratic set-summary extension, not an unrestricted pair-interaction network.

## 3. Declared student recipe

Use original ten-view Compact with the pinned ImageNet MobileNetV3-small initialization and fresh 102-class heads, not a Phase I trained student checkpoint. Train every encoder/head parameter, retaining the model's frozen BatchNorm running statistics in all arms; disclose this explicitly. Keep the ten-view inference layout, bilinear resize to 224, normalization and arithmetic mean of the two branch probabilities unchanged.

Matched-update endpoint: 60 epochs, batch 12, all 1,020 training photographs once per epoch, 85 updates/epoch, 5,100 real updates/trajectory. AdamW: head LR 1e−3, encoder LR 1e−4, weight decay 1e−4, betas (0.9,0.999), epsilon 1e−8. No clipping, gradient accumulation or mixed-precision scaler in the first pilot. Full forward/update arithmetic is float32. Warm up linearly for 425 updates (five epochs), then cosine decay to 1% of each peak LR at update 5,100. Scheduler advances after every actual optimizer step; temporary branches use the current optimizer/scheduler state and restore it. No virtual LR multiplier.

Use the existing profile objective unchanged: ordinary global KD at T=4, alpha=0.25, plus 0.25 times the mean same-view candidate KD at T=4 over four selected teaching views. The ordinary component is `(1−alpha)*mean(branch CE)+alpha*T²*KL(teacher_T || tempered final mixture)`. Candidate KD uses the detail classifier on each selected crop. No additional relative, consistency, controller or interaction term enters the student loss.

This is a stronger, declared training opportunity than the five-update profile, not proof of a competent result or optimal MobileNet recipe. All four arms get the same opportunity. Report its entire learning curve; do not use improvement over Phase I's short recipe as evidence for the policy.

## 4. Candidate images and teacher targets

Keep sixteen stable IDs per photograph, but replace the profile's one-scale grid with a deterministic position-and-scale menu: four square crops at each side fraction 0.35, 0.50, 0.65 and 0.80 of the decoded photograph's shorter side. At each scale choose four distinct integer top-left locations uniformly without replacement from valid positions, using an image-ID keyed RNG with fixed seed 20261017. Reject an impossible/duplicate raster menu rather than silently replacing a view. Save integer boxes, source hashes and geometry before scoring. This is a fixed multi-scale pool, not epoch-wise resampling or exhaustive crop search.

Augmentation is horizontal flip with probability 0.5, keyed by training seed, epoch and image ID, shared by teacher and student. Apply the flip to the whole photograph and map candidate coordinates accordingly. No color jitter or extra random resized crop is implied. Recognition still has ten deterministic spatial views of that augmented photograph. The varied teaching positions/scales and flips are the declared augmentation access; every arm receives the same access.

Frozen generic DINOv2-B/14 and the retained train-fitted Flowers head supply targets, with the retained 448-pixel teacher transform applied to each whole image/candidate crop. Precompute only train targets for both flip states: 1,020 × 17 × 2 = 34,680 teacher-view observations, reusable across seeds/arms because geometry is fixed. Store logits/identity/provenance, not an unbounded full feature cache. No teacher refit, validation/test pool or validation labels in target production. Teacher pretraining/task-head exposure limitations remain in the historical reports.

All candidate inputs/teacher outputs/learner-conditioned features are fixed across the nine sets of an episode. Retain the original eight feature meanings: normalized crop top-left x/y, teacher/student normalized entropy, teacher top-two margin, student probability of the teacher winner, teacher-to-student KL, and top-class agreement. Use the complete fixed candidate pool and the current pre-outcome student. Neither features nor scaling may inspect which set is being scored or the current probe utility.

Teacher precomputation is sequential and unloaded before student trajectories. No simultaneous model forks or unrolled graphs. The old 4090/50 GB profile supports this hardware as an option, not a memory/storage/time guarantee for this new runner. An executable cache/checkpoint retention estimate and bounded resource admission are still required.

## 5. Real selections, anchor credit and feedback

For the first five epochs all arms use matched random-view selections. Thereafter each teaching photograph receives its own 16-candidate pool/nine-set menu; its policy selects four views from scores sealed before the update. One designated anchor receives a feedback episode every 20 post-warmup real updates: offsets 20,40,…,4,660. This gives 233 feedback episodes/trajectory, not one repeated anchor. Other teaching photographs' already selected inputs, labels and order remain fixed during that anchor's temporary comparisons.

Choose the anchor cyclically among the least-used eligible members of the current teaching batch, breaking ties with a fixed seed-keyed order. Save anchor/group counts. Sample 24 training probe photographs without replacement, excluding every teaching image and known duplicate group; choose classes cyclically from a seed-keyed permutation, then an eligible photograph in each chosen class. Fail if the frozen population cannot satisfy the rules. Probe images may have appeared in earlier training or teacher-head fitting. They are training feedback, never independent generalization evidence.

Keep the v1 nine-set sampler: one fixed-size quartet, a separate reference set, and four additional distinct sets; exactly four views/set. Two declared common-random seeds per episode, derived from seed and real-step index; every candidate is evaluated from the identical snapshot and matched repeat state. Compute one actual AdamW step, then the fixed ten-view recognition probe. Restore registered parameters, gradients, flags, modes, buffers, optimizer, scheduler and RNG on success and failure. Persist incomplete work and abort on an actual failure; no hidden native retry.

There are 18 temporary steps and 18 probe evaluations per episode: 4,194 of each per trajectory; 100,656 probe-image evaluations/trajectory. All diagnostic repeats and reference evaluations count. These are schedule counts, not elapsed-time estimates.

For A/I/C, commit the pre-scored choice first, then make the recorded feedback available to fitting. The first five feedback episodes use matched random selections while collecting experience. Afterward fit the declared model to its own completed history. Select ridge from {1e−8,1e−6,1e−4}: earliest 80% of complete snapshot groups for fitting, latest 20% (at least one group) for selection; ties use lower MSE then larger ridge. Fit scaling on the fitting side only; after selection explicitly refit on all earlier history. Refresh only after a completed feedback episode. Current episode outcomes cannot change its choice. All three learned policies receive the same cadence/grid/menu allowance, not identical utilities after their students diverge.

## 6. Assessment stages and measurement floor

Save recognition curves at epochs 0,5,10,…,60 using fixed unaugmented validation inference. The primary endpoint is the epoch-60 checkpoint for every arm/seed, not the best validation epoch. Save that endpoint, last/resumable state and declared curve records; do not select checkpoints from utility-regression scores. No pilot test-set evaluation.

Summarize feedback separately over epochs 6–20,21–40,41–60. For predictor-only comparison, each trajectory supplies a common recorded history to all three shadow regressors. Fit on earlier complete snapshot groups and assess their sealed decisions on later unseen groups; no row-wise split. Mark shadow fitting/scoring as diagnostic cost. Do not describe an offline oracle menu choice as an executed policy. Report MSE, selected utility, regret, selection disagreements, actual rank and per-anchor/per-class coverage. Online trajectory outcomes remain separate.

Use float64 probe scoring **from branch logits**, retain every per-photo loss, and calculate quartet contrasts directly as mean(−Lac−Lbd+Lad+Lbc). Keep both repeat tables. Float32 forward/update errors remain possible. Repeat disagreement is not sampling uncertainty; probe resampling variation is not hardware noise.

At the first scheduled feedback in each stage, for every arm/seed, execute the first repeat a second time from the same snapshot and identical random state: nine extra temporary steps/probes each time, classified as diagnostic overhead (27/trajectory). Let ε be the maximum absolute difference in per-photo quartet contrast between each same-seed replay and its original over these checks, with a minimum floor 1e−8 loss units. Preserve the raw comparisons; do not inflate the temporary LR or alter model precision in response.

Prospective engineering materiality rule: an episode qualifies only if both repeat contrasts have the same nonzero sign and the smaller absolute contrast exceeds both 10ε and 5% of the larger repeat menu-utility range. Report zero ranges separately. Also report leave-one-probe-out contrasts and complete unthresholded distributions. These thresholds are Main's predeclared decision aids, not empirical noise estimates or standard significance cutoffs.

Stage-one evidence for pursuing interactions requires qualifying outcomes on at least 20% of feedback episodes in **each** stage, at least 30 distinct anchors overall, and no single probe photograph controlling over half of those qualifications under leave-one-out analysis. Failing this rule does not prove global additivity; it prevents a claim that this pilot established a robust usable signal.

## 7. Recognition and selection decision rules

Report all seeds, all classes, macro recall (primary), accuracy (secondary), NLL, paired corrections/regressions and harms. Validation classes have equal support, but retain the metric definitions explicitly. Flowers results remain conditional development evidence after prior use.

Selection hurdle: on the common prospective held-out snapshot records, I must lower mean menu regret versus both A and C by at least 5% of their mean menu-utility range, with positive direction for every seed. When the relevant mean range is zero, this hurdle fails rather than divides by zero. Report all stages and trajectories, not only those helping I.

Recognition hurdle: epoch-60 I must exceed **each** of R, A and C by at least 0.5 percentage points in three-seed mean macro recall, with positive direction for every seed. For conditional uncertainty, use 10,000 stratified paired photograph bootstraps, seed 20261017, preserving class support and the entire three-seed prediction vector per sampled photograph. Report ordinary two-sided 95% intervals for all contrasts and one-sided 98.333…% lower bounds for the three I-versus-control claims (Bonferroni familywise 5%). Every adjusted lower bound must exceed zero. These intervals condition on the three trained seeds and do not estimate arbitrary training-seed variation or erase development reuse. No equivalence claim from a nonsignificant difference.

The complete candidate earns consideration for broader work only when the interaction-measurement, common-record selection and recognition hurdles all pass, **and** the cost comparison below is favorable. A benefit over random alone is insufficient. Better regression alone is insufficient. A positive result would justify a later external-task protocol, not prove novelty, semantic complementarity or the mechanism in all data. If a hurdle fails, preserve/report it and prefer the simpler supported method; no automatic rescue sweep or 400-epoch extension.

## 8. Two budgets, with honest diagnostic accounting

Matched student training means the same 5,100 real updates, population, four selected teaching views, ten recognition views and selection opportunities. Count teacher observations, candidate-feature forwards, training/probe forwards, temporary steps, controller fits/grid trials/SVDs, search enumeration and failed work. Instrument synchronization-aware critical-path wall time and peak memory, not view count as a speed surrogate.

For standalone policy cost, include everything the method needs: teacher targets, candidate features, selection, necessary feedback, fitting and real updates. Include common data preparation/evaluation identically, and disclose it separately. Charge the complete reusable teacher-target computation once to **each hypothetical independent method**, while reporting its one-time physical shared execution separately. Never multiply physical spending or pretend shared teacher work is free.

Random's feedback episodes and shadow comparisons are diagnostic-only; all physical work stays in the bill/resource total, but those costs do not make a hypothetical random learner slower. Extra same-seed replays and all shadow predictors are diagnostic-only for every arm. The v1 profile's times cannot be substituted for these separated costs.

Matched-total-cost comparison: after sealing the 60-epoch endpoints and cost records, continue each existing random trajectory with useful real updates until its standalone cost reaches the **largest** standalone cost among A/I/C for the same seed. Retain the interpolation-free last completed checkpoint at or below each individual learned-arm budget; compare each learned arm to random at its own budget, including any unspent residual. Continue the already-decayed final LR at 1% peak, with the same data/augmentation, no new search or checkpoint selection. Hard cap at 200 total random epochs; if that cap or the separately approved resource window prevents matching, report cost matching incomplete and do not claim the total-cost hurdle passed. This is a bounded cost control, not an interaction-arm rescue extension. Separate authority for its exact bounded resource queue is required before running.

The cost hurdle requires I's positive macro-recall gain over random at I's budget, in every seed, with a positive adjusted lower bound using the same conditional paired-bootstrap method. A/I/C are matched on real updates, **not** exact total cost; report their costs and Pareto points without claiming a cost-matched interaction-versus-additive win. If I costs more than A/C, any recognition increment is an accuracy–training-cost trade-off, not automatic efficiency superiority. This first pilot's matched-total-cost inference is specifically against useful additional random-view training. A later equal-total-cost A/I/C comparison would be a separate predeclared extension, not a claim supplied by this pilot. All four deploy the identical Compact path.

## 9. Implementation acceptance and handoff

Before native release, implement and generated-test the broader crop/flip mapping, cache identity, full schedule, common initializations, per-image menus, rolling controller fit, chronological shadow assessment, numerical repeats, curve/endpoint selection, split exclusions, cost accounting/continuation and interrupted-run preservation. The source v2 demo does not implement these image-runner features. Verify package inputs/runtime, native full-model state isolation, per-photo precision parity, resource bounds and off-instance custody/Stop controls on the actual admitted host. Routine admission belongs inside the eventual integrated run, not another research campaign.

Rubric impact: experimental controls, implementation depth, reproducibility, critical interpretation. Evidence: [original profile methods](PHASE_II_TEACHING_POLICY_PROFILE_METHODS.md), [profile findings](PHASE_II_TEACHING_POLICY_PROFILE_FINDINGS.md), [review and prior-work attribution](PHASE_II_TEACHING_POLICY_REVIEW.md), and the Initiator's supplied corrections. New thresholds/schedule/geometry are prospective Main engineering choices. No new citation or empirical result is invented. Self-review: Main only, not independent-person acceptance. Files changed: new v2 source/tests/specification/protocol/readiness and compact records; no original artifact overwritten. Next handoff: implement/admit this pilot runner, then seek only genuinely needed bounded compute authority. Do not rent now.
