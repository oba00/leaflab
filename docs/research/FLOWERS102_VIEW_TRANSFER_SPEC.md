# Flowers 102 view conditioned transfer design proposal

**Completed execution update, 16 October:** this approved fixed design has now
been executed and closed. C meets the development floor but nearly ties D;
correct relative correspondence is not established as the mechanism. See
[final findings](FLOWERS102_VIEW_TRANSFER_FINDINGS.md) and
[methods](FLOWERS102_VIEW_TRANSFER_METHODS.md). Proposal/readiness statements
below remain chronological history; no new run is authorized.

16 October 2026 · Main Supervisor · Proposed for human review, not an approved run.

**Preparation update:** The approved source work is now complete:104generated/affected checks pass and a sealed, independently byte-verified package is available. [Current readiness](FLOWERS102_VIEW_TRANSFER_READINESS.md) supersedes the historical “not implemented/not runnable” wording below. No teacher-view extraction, native fit or GPU action has occurred; fresh bounded execution authority remains separate.

**Approval update:** The Initiator subsequently replied “yes go ahead”, approving this design and source preparation, including the fixed auxiliary coefficients. Native extraction/training and GPU authority remain separate. The proposal wording below is retained as design history; the [implementation plan](../superpowers/plans/2026-10-16-flowers102-view-transfer.md) governs preparation.

## Decision and current evidence

Keep ordinary final-output distillation at **T=4, α=0.25** as the established small-model reference. Its three-seed mean validation accuracy is **88.4314%**, compared with matched supervised Compact at **86.7647%**. The next candidate must beat ordinary KD and ordinary view-matched KD, not merely the supervised model.

This proposal adds one training-only component: transfer the teacher's **change in relative class preference from overview to detail**. It does not change the student architecture, deployment views or final fusion. No implementation, target extraction, model execution or GPU restart has occurred for this proposal. The previous run is complete, backed up and Stopped; it will not be reopened.

Sources: completed [findings](FLOWERS102_DISTILLATION_FINDINGS.md), [methods](FLOWERS102_DISTILLATION_METHODS.md), [class appendix](FLOWERS102_DISTILLATION_CLASSES.md) and [teacher findings](FLOWERS102_DINOV2_FINDINGS.md). The Initiator's supplied review motivates this specification; the equations and numerical choices below are Main's proposed design, not an already approved mechanism.

The supplied lower bound is valid: 110 regressions minus at most 3 × 4 teacher-wrong seed–photo records leaves **at least 98 regressions on teacher-correct photographs**. This uses aggregate counts, not a fresh per-photo join. It does not diagnose training-target quality, crop informativeness, optimization or capacity. No confidence filter follows from this deduction.

## Options considered

| Approach | Advantage | Limitation | Disposition |
|---|---|---|---|
| Ordinary view-matched KD only | Direct, established supervision of corresponding inputs | Does not isolate a custom transfer mechanism | Mandatory control and usable outcome if it wins |
| Squared matching of cross-view logit changes | Simple, explicit relative evidence target | Sensitive to logit scale and introduces a differently scaled loss | Not selected for this first proposal |
| KL matching of distributions formed from cross-view logit changes | Uses the same detached logits and KL machinery as ordinary KD; ignores class-independent logit offsets | Still scale-sensitive; may emphasize changes in implausible classes | Recommended candidate, subject to review |

The third option is a relational loss formulation, not a demonstrated novel algorithm. It supplies no new teacher information beyond the matched-view control; it changes how the student is penalized for failing to reproduce that information.

## 1. Data and targets

Use the existing official 1,020 training photographs and 1,020 validation photographs. The 6,149 test images remain excluded. No new task images, training on validation, teacher refit or tomato-demo change is proposed.

Keep two distinct teacher target sets:

1. **Existing global target:** the retained DINO center-crop logits used by the successful ordinary-KD study. Reuse these unchanged for global KD.
2. **New aligned-view targets:** exactly ten teacher outputs per training photograph: the complete EXIF-oriented photograph and the nine existing Compact detail rectangles. These require **10,200 new DINO forward observations**, extracted once and shared across all new arms and seeds. No validation or test teacher-view extraction is proposed.

The new cache must not be synthesized from old whole-image features. The generic frozen DINOv2-B/14 encoder and retained λ=10⁻⁶ classifier stay fixed. Use the same final LayerNorm CLS feature (`x_norm_clstoken`, 768 dimensions) and retained linear-head calculation, without added unit normalization or feature standardization. Their outputs on these new inputs are teacher predictions, not verified crop labels; the earlier 99.61% validation result does not certify crop-level accuracy.

### Exact visible-region correspondence

After EXIF orientation and RGB conversion, compute the nine rectangles on the original photograph. Upper-left coordinates are `{0, 0.25, 0.5} × {0, 0.25, 0.5}`, with width and height each one half of the image. Use floor for upper-left and ceil for lower-right, matching existing Compact.

Crop once. Resize that complete rectangle directly to 224×224 for Compact and 448×448 for DINO, using bilinear interpolation and the declared ImageNet normalization. Apply **no second center crop, padding, or stochastic augmentation**. This preserves corresponding visible regions, not identical pixels or spatial resolution. Aspect ratio is distorted equally by the two direct-square recipes. This is a deliberate new teacher-input recipe, separate from the unchanged center-crop global cache.

Retain image ID, source byte hash, oriented dimensions, integer crop bounds, view index, resize/normalization recipe, encoder/head identities and logits. Cache admission must reject missing/duplicate views, wrong split IDs, wrong class ordering and nonfinite scores. No skip-and-continue replacement of failed views.

## 2. Exact proposed objective

Let K=102. For one photograph, let s₀ be the student's existing overview logits and sⱼ, j=1…9, its existing pre-attention region-classifier logits. Let b be its attention-pooled detail logits. These outputs already exist; no new prediction head is needed.

Let t₀ and tⱼ be the newly computed teacher logits for the corresponding overview and detail regions. Let tᵍ be the retained, distinct center-crop teacher logits. All teacher values are detached. Fix T=4 throughout.

The unchanged deployed student distribution is

\[
p=\tfrac12[\operatorname{softmax}(s_0)+\operatorname{softmax}(b)].
\]

Keep the complete successful ordinary-KD objective:

\[
H=\tfrac12[\mathrm{CE}(s_0,y)+\mathrm{CE}(b,y)],\qquad
G=0.75H+0.25T^2\mathrm{KL}\!\left(
\operatorname{softmax}(t^g/T)\,\|\,
\operatorname{softmax}(\log p/T)\right).
\]

As before, compute log p through logaddexp of the branch log-softmax values. Do not replace the probability mixture by averaged logits. The hard-label coefficient remains **0.75 in every arm**; adding an auxiliary loss does not renormalize G.

### Ordinary matched-view control

\[
V=\frac{T^2}{10}\sum_{j=0}^{9}
\mathrm{KL}\!\left(\operatorname{softmax}(t_j/T)
\,\|\,\operatorname{softmax}(s_j/T)\right).
\]

This supervises actual region logits, not attention weights or the pooled detail prediction repeated nine times. It does not give every crop the full-photo teacher answer or a new hard disease/category label.

### Proposed relative-evidence component

For each detail view define

\[
r^S_j=\operatorname{softmax}((s_j-s_0)/T),\qquad
r^T_j=\operatorname{softmax}((t_j-t_0)/T),
\]

\[
R=\frac{T^2}{9}\sum_{j=1}^{9}\mathrm{KL}(r^T_j\,\|\,r^S_j).
\]

These are **relative-evidence distributions**, not probabilities that the detail crop belongs to a flower class and not application confidence percentages. For any classes c and d,

\[
T\log(r_{j,c}/r_{j,d})
=(z_{j,c}-z_{j,d})-(z_{0,c}-z_{0,d}).
\]

Thus the target describes how a class margin changes when moving from the overview to that detail. It can ask the student to become less certain, reverse a preference or preserve one; it does not require all views to agree. Use all 102 classes: no evaluation-informed competitor selection or confidence gate.

Use stable log-softmax arithmetic. Gradients flow through both sⱼ and s₀; neither student term is detached. All teacher terms are detached. Average each KL over photographs, sum over classes, then average over the declared number of views.

**Important mathematical limitation:** perfect per-view probability matching already implies R=0. R is an additional coupling of the same prediction errors, not independent information or an automatically novel supervisory signal. It can also overemphasize relative changes among unlikely classes. Testing whether this emphasis helps is the experiment.

## 3. Four proposed conditions

| Arm | Objective | Question |
|---|---|---|
| A: ordinary KD | G | Does the established recipe reproduce under the new matched execution? |
| B: ordinary view-matched KD | G + 0.25 V | Do corresponding teacher targets alone improve recognition? |
| C: proposed relative-evidence KD | G + 0.25 V + 0.10 R | Does the relative component improve on ordinary view matching? |
| D: disrupted relative correspondence | G + 0.25 V + 0.10 Rπ | Does correct pairing matter for the extra component? |

The new coefficients 0.25 and 0.10 are **proposed fixed engineering choices**, not values selected from results or proven optimal. There is one declared recipe per arm, no coefficient sweep. C and D have identical loss structure and weights; B is the no-relative-term ablation. Equal scalar weights do not guarantee equal gradient norms or compute, so both loss components and measured resource use must be reported.

All B/C/D receive exactly the same teacher information, student views, hard-label coefficient and global KD targets. A intentionally omits the new view supervision. D leaves both G and V completely unchanged; only the teacher association inside R is disrupted.

### Exact disrupted mapping

For each training image and epoch, generate a deterministic permutation π of the nine detail indices with no fixed points. Sort the indices by SHA256 of the UTF-8 string `flowers102-relative-evidence-v1|image_id|epoch|detail_index`, replacing the last three fields with unpadded decimal integers (epochs 1–20, detail indices 1–9). Break a hypothetical hash tie by index. Map each index in this order to the next, cycling the last to the first. Store the complete mapping schedule before training.

This is a nine-cycle permutation, not a claim of sampling uniformly from every possible derangement. The schedule is the same across all student seeds and does not consume their model/data-order random streams. In Rπ use softmax((tπ(j)−t₀)/T) for student view j. Every detail target is used once per photograph, the overview anchor is untouched, and no other photograph's information is introduced. Image/epoch-dependent mapping avoids prescribing a single fixed inverse association; it does not prove that every possible shortcut is absent.

C beating D alone would not establish usefulness: a deliberately mismatched target may simply be harmful. C must also beat A and B. This control tests the association in this particular loss, not a causal explanation of the historical 110 regressions.

## 4. Matching and selection

Propose **four conditions × seeds 17, 29, 43 = 12 fresh fits**. These are a new controlled study, not another ordinary-KD temperature grid. Preserve the historical selected result unchanged and report it alongside the new A; do not choose whichever historical baseline makes the new method look best.

All four arms start from the same pinned ImageNet initializer and fresh heads, not from trained KD checkpoints. Match full initial-state and per-epoch order digests within each seed. Keep Compact's existing 20 epochs, batch 12, 1,700 updates, optimizer, learning rates, trained encoder blocks, frozen BatchNorm statistics, deterministic views and final fusion. No extra hard-label crop supervision, augmentation, schedule, backbone or selector change is bundled into the treatment.

Each arm has the same 20 validation checkpoint opportunities; highest accuracy wins, ties keep the earlier epoch. No new hyperparameter selection or per-seed recipe choice. If a recipe fails numerically, preserve the failure and do not replace it silently. A clear implementation defect requires separate correction and documented disposition before any future rerun.

Identical student forward counts do not mean equal training time. Record extraction time once, all fit times, peak memory and inference equivalence. No teacher or extra R/V computation is used at deployment.

## 5. Findings required before claiming benefit

Report all 12 fits, all 102 classes and exact paired C−A, C−B and C−D outcomes. Include B−A so a simpler successful method receives credit. For each contrast report accuracy/macro recall, net correct counts, corrections, regressions and class changes per seed; repeated seed evaluations are not independent photographs.

The proposed minimum development evidence is a positive mean C−A and C−B, with C−B positive in all three seeds. Report effect sizes rather than equating a one-photo gain with a large practical improvement. C−D is supporting correspondence evidence, not a substitute for beating B. If only B improves, retain B and reject a contribution claim for R. If C does not beat the appropriate controls, close this formulation without another unapproved sweep.

These criteria do not yield statistical significance, independent confirmation or novelty by themselves. The validation set has informed teacher selection, KD selection and this design. Final test access remains a separate decision after method, selection and overlap policy are fixed. Previously recorded duplicate candidates and pretraining-exposure limitations remain in force.

## 6. Checks before any native release

Preparation, if this design is approved, should use generated fixtures to verify:

- Exact EXIF/original-coordinate crop parity, including odd image dimensions; no nested center crop.
- Closed train-only target IDs, all ten views, encoder/head provenance and source hashes.
- A reproduces the existing G; V weight zero reduces B to A; R weight zero reduces C to B.
- Class-independent logit shifts leave R unchanged; perfect matching gives zero KL; an identical overview/detail produces a uniform relative distribution.
- R permits different view predictions, and its class-margin identity holds numerically.
- Teacher gradient absence, intended student gradients, finite stable reductions and unchanged inference/state-dict keys.
- The disrupted mapping preserves every within-photo target exactly once, changes no overview/global/ordinary-view target, has no fixed points and does not alter data order.
- Matched initialization, data order, checkpoint selection, all-seed accounting and failure/custody behavior.

The future remote stage must independently verify actual teacher-view extraction and real tensor outputs; generated tests cannot certify crop-teacher quality or CUDA readiness. Preserve new targets, selected and last checkpoints, optimizer/RNG, predictions, histories, source and control receipts with destination count/size/hash readback before a separately authorized Stop.

**Not runnable yet:** the design needs review, source implementation/generated verification, a sealed package, and fresh bounded resource authorization covering extraction, fitting, audit and backup. Existing stopped hosts are not automatically restarted. No real images, models, tensors or feature arrays are executed on the Mac for this proposal.

## 7. Attribution and limits

- [Beyer et al., Knowledge distillation: A good teacher is patient and consistent, CVPR 2022](https://arxiv.org/html/2106.05237v2) explicitly study corresponding teacher/student views, including Flowers 102. Their settings differ substantially from this bounded Compact study. View matching is a control, not our invention.
- [Jin, Wang and Lin, Multi-Level Logit Distillation, CVPR 2023](https://openaccess.thecvf.com/content/CVPR2023/html/Jin_Multi-Level_Logit_Distillation_CVPR_2023_paper.html) align predictions at instance, batch and category levels. The publisher abstract establishes related relational work; this proposal does not claim an exhaustive novelty review or that its equation is absent from prior literature.
- The unchanged global objective retains established temperature-scaled KD attribution in the completed methods. DINO's stronger pretraining and Flowers retrieval-source disclosure remain explicit.

The proposed contribution would be empirical evidence for a specific additional transfer objective at unchanged student deployment cost, contingent on matched-control gains and a fuller literature comparison. No firstness, guaranteed gain or representation-bottleneck diagnosis is asserted.

## 8. Review and handoff

**Affected rubric:** experimental design, implementation depth, reproducibility, evidence-based critical discussion and accurate attribution. This document supports design quality only, not a new measured result or institutional approval.

**Ownership:** Main-only specification; registered A/B/C remain on hold. This is Main self-review, not independent-person acceptance.

**Self-review:** separates old global targets from new aligned-view targets; holds hard-label weight fixed; exposes the relative loss's redundancy at exact matching; isolates within-photo disruption; discloses new teacher preprocessing and unknown crop reliability; retains all historical findings and test exclusion. New numerical coefficients and success floor are explicitly proposals.

**Files changed in this milestone:** this specification; current headers in PROJECT.md, idea_brief.md, docs/source_of_truth.md, docs/decisions.md, docs/project_status.md, docs/next_actions.md, docs/contribution_matrix.md and docs/weekly_reports.md. No experimental source, result, checkpoint, demo or provider state changed.

**Next handoff:** human review of the proposed equations, four conditions and fixed coefficients. Approval would permit a source-preparation plan; it would not by itself authorize teacher extraction, a GPU start or protected-test use.
