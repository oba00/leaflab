# Flowers 102: view-matched training improves Compact; the relative mechanism remains unresolved

16 October 2026 · Main Supervisor · Completed fixed twelve-fit study, audited and preserved. GPU instance 56207047 is Exited / Stopped, not deleted.

## Executive summary

- **The small recognizer improved without changing deployment.** Ordinary view-matched distillation (B) reaches **92.2222% mean validation accuracy**, compared with **88.4314%** for the fresh ordinary-distillation baseline (A): **+3.7908 percentage points**, with gains in every seed.
- **The proposed relative term adds a smaller measured gain over B.** C reaches **92.9739%**, adding **+0.7516 points**; the seed-matched gains are **15, 2 and 6 correct photographs** out of 1,020. It passes the declared minimum development floor.
- **The control prevents a strong mechanism claim.** Disrupted relative correspondence (D) reaches **92.9085%**. C−D is only **+0.0654 points** on average, with net changes **+2, −1 and +1**. Correct overview-to-detail pairing has not shown a convincing, consistent advantage over this control.
- These are **repeatedly exposed, checkpoint-selected validation results**, not held-test confirmation or proof of a novel algorithm. All twelve fits are reported; no seed or condition was replaced. The tomato demo and protected test remain unchanged.

The useful result is a stronger Compact training recipe. The strongest scientific conclusion is about the benefit of view-matched teacher supervision in this controlled setup. C is an empirical development candidate; this run does not establish that its intended correspondence-specific mechanism explains its gain.

## 1. What was tested

A frozen DINOv2 teacher supplied training targets for the exact visible regions used by Compact: one overview and nine detail crops. Compact itself remained the same 1,114,194-parameter model, using the same ten 224-pixel views and final average of overview/detail probabilities. The teacher is used during training only.

| Arm | Training objective | Role |
|---|---|---|
| A: ordinary | G | Fresh reproduction of retained ordinary output distillation |
| B: view_matched | G + 0.25 V | Established corresponding-view distillation control |
| C: relative | G + 0.25 V + 0.10 R | Proposed transfer of overview-to-detail class-preference changes |
| D: disrupted | G + 0.25 V + 0.10 Rπ | Same extra loss, with teacher detail associations disrupted within each photograph |

All four retain the same global teacher target, temperature 4 and hard-label coefficient 0.75. B/C/D have the same teacher-view information. Only the use of that information differs. The [methods](FLOWERS102_VIEW_TRANSFER_METHODS.md) define every term and the deterministic disruption.

Data: **1,020 official training + 1,020 official validation images**, ten per class per split. All **6,149 test images were absent from execution**. Each arm was trained from fresh matched initialization for seeds 17, 29 and 43, twenty epochs and 1,700 updates. No coefficient sweep or extra training retry occurred.

## 2. Every condition and seed

Accuracy equals macro recall here because every validation class has exactly ten images. Each fit finishes all twenty epochs; the reported checkpoint is the earliest epoch attaining that fit's highest validation accuracy.

| Condition | Seed | Correct / 1,020 | Accuracy / macro recall | Selected epoch |
|---|---:|---:|---:|---:|
| A — Ordinary KD | 17 | 891 | 87.3529% | 15 |
| B — View-matched KD | 17 | 931 | 91.2745% | 20 |
| C — Relative transfer | 17 | 946 | 92.7451% | 18 |
| D — Disrupted control | 17 | 944 | 92.5490% | 18 |
| A — Ordinary KD | 29 | 917 | 89.9020% | 10 |
| B — View-matched KD | 29 | 951 | 93.2353% | 20 |
| C — Relative transfer | 29 | 953 | 93.4314% | 20 |
| D — Disrupted control | 29 | 954 | 93.5294% | 20 |
| A — Ordinary KD | 43 | 898 | 88.0392% | 15 |
| B — View-matched KD | 43 | 940 | 92.1569% | 19 |
| C — Relative transfer | 43 | 946 | 92.7451% | 20 |
| D — Disrupted control | 43 | 945 | 92.6471% | 19 |

| Condition | Mean accuracy / macro recall across seeds |
|---|---:|
| A — Ordinary KD | 88.4314% |
| B — View-matched KD | 92.2222% |
| C — Relative transfer | 92.9739% |
| D — Disrupted control | 92.9085% |

These are means over three trained models evaluated on the **same 1,020 photographs**, not three independent evaluation sets. The fresh A mean equals the retained ordinary-KD mean; the matched fresh A remains the comparison baseline. The historical supervised mean (86.7647%) and historical DINO teacher result (99.6078%) are context from earlier studies, not additional arms trained here. See [ordinary KD findings](FLOWERS102_DISTILLATION_FINDINGS.md) and [teacher findings](FLOWERS102_DINOV2_FINDINGS.md).

## 3. Paired corrections and regressions

A correction means the new arm is correct where its matched baseline is wrong; a regression means the reverse. Both are joined by exact image ID and label. Net correct = corrections − regressions. One image changes a seed's accuracy by approximately 0.0980 percentage points.

| Contrast | Seed | Difference (percentage points) | Corrections | Regressions | Net correct |
|---|---:|---:|---:|---:|---:|
| B-A | 17 | +3.9216 | 54 | 14 | +40 |
| B-A | 29 | +3.3333 | 52 | 18 | +34 |
| B-A | 43 | +4.1176 | 61 | 19 | +42 |
| C-A | 17 | +5.3922 | 68 | 13 | +55 |
| C-A | 29 | +3.5294 | 53 | 17 | +36 |
| C-A | 43 | +4.7059 | 65 | 17 | +48 |
| C-B | 17 | +1.4706 | 27 | 12 | +15 |
| C-B | 29 | +0.1961 | 15 | 13 | +2 |
| C-B | 43 | +0.5882 | 18 | 12 | +6 |
| C-D | 17 | +0.1961 | 4 | 2 | +2 |
| C-D | 29 | -0.0980 | 1 | 2 | -1 |
| C-D | 43 | +0.0980 | 11 | 10 | +1 |

| Contrast | Mean difference (points) | Total corrections | Total regressions | Class means improved / worsened / tied |
|---|---:|---:|---:|---:|
| B-A | +3.7908 | 167 | 51 | 52 / 7 / 43 |
| C-A | +4.5425 | 186 | 47 | 58 / 6 / 38 |
| C-B | +0.7516 | 60 | 37 | 22 / 13 / 67 |
| C-D | +0.0654 | 16 | 14 | 13 / 7 / 82 |

Totals count **seed–photograph records**, not distinct photographs. The same image may be corrected in more than one seed. Class directions compare each class's recall averaged across the three seeds. Full class means, every seed's class recalls, class-level corrections/regressions and exact changed image IDs are in the [all-class appendix](FLOWERS102_VIEW_TRANSFER_CLASSES.md) and retained audit.

### B−A: most of the gain comes from corresponding-view supervision

B improves all three seeds by 34–42 correct images, for 167 corrections and 51 regressions across seed–photo records. Fifty-two class means improve, seven worsen and forty-three tie. This is a substantial development improvement over the existing ordinary-KD recipe, at unchanged student architecture and deployment inputs.

This comparison tests the full addition of V, including additional per-view supervision and training gradients. It does not isolate teacher-view information from every possible alternative auxiliary objective, nor establish superiority over an independently optimized small-model recipe.

### C−B: the extra relative term helps in this fixed comparison

C improves all three seeds, but the effect is uneven: +15, +2 and +6 images. Its 60 corrections are partly offset by 37 regressions. Twenty-two class means improve while thirteen worsen. The mean +0.7516-point increment is real in the saved predictions; it should not be presented as uniformly large or harmless.

The prespecified development floor—C mean above A and C above B in all three seeds—is met. That floor was not a significance test, a minimum practically important effect, or a guarantee of held-test success.

### C−D: correct pairing is not established as the reason

D remains within one or two net correct images of C in every seed and exceeds C in seed 29. Across seeds C corrects 16 D errors but introduces 14 errors, leaving a total net difference of two seed–photo records.

The outcomes therefore do **not** justify “the relative loss works because it preserves correct cross-view correspondence.” The extra term may have a more general optimization or regularization effect; that is a hypothesis, not a diagnosis from this run. Nor does a near-tie prove that correspondence can never matter under other protocols. We did not select D as a new winner, tune its disruption or run another sweep.

## 4. Runtime and deployment outcome

All twelve fits and their audits completed successfully. The aligned teacher cache required **10,200 training-view observations in 189.84 seconds**. The twelve fit times sum to **3,227.40 seconds (53.79 minutes)**, with individual fits taking 239.81–278.00 seconds. This includes each fit's validation and checkpoint work; it is not pure kernel time.

All arms deploy the same network and ten-view inference. Same-host batch-one measurements used 100 fixed training images after ten warm-ups per checkpoint. Forward p50 ranged **6.328–6.365 ms for A/B/C** (D extends the overall minimum to 6.325 ms); full decode/hash/preprocess/transfer/forward p50 ranged **21.69–23.76 ms** across all checkpoints. The exact all-seed table is in the methods. Peak allocated inference memory was **98,816,000 bytes** for every checkpoint.

These observations support unchanged deployment structure, not a statistically established speed improvement. No new DINO latency measurement was performed, and earlier cross-host/runtime numbers are not a fair direct benchmark.

## 5. What the result supports—and what it does not

Supported:

- A complete, automatic small recognizer trained with corresponding-view teacher supervision performs better on the declared validation population than the matched ordinary-KD baseline.
- Adding the fixed relative term yields a further modest all-seed validation gain over B in this experiment.
- The preserved checkpoint architecture, inputs and inference cost structure remain unchanged; there is no deployed teacher, crop search, gate or reference voting.
- The control and all negative changes are retained, rather than reporting only favorable comparisons.

Not established:

- Statistical significance, independent final-test performance, field/application validity or a calibrated confidence claim.
- That correct cross-view correspondence is the distinctive cause of C's improvement.
- Novelty, firstness, an exhaustive literature comparison, or superiority over all competent small-model training recipes.
- A representation-bottleneck diagnosis, reliable teacher labels for every detail crop, or benefit from retuning coefficients.
- That the student matches the teacher's historical recognition level.

Ordinary distillation and view matching must receive established-work credit. The methods provide attribution, including the teacher and related relational distillation. R reuses V's teacher information; exact per-view matching already makes R zero.

## 6. Limitations that remain active

Validation has informed teacher-head selection, earlier KD selection, this design and the selected epoch of every current fit. There is no fresh independent confirmation. Ten validation images per class make per-class changes coarse; repeated seeds do not create new photographs.

Historical duplicate candidates and unknown physical-subject grouping remain unresolved. The previous intake's train/test and validation/test overlap findings are retained in the methods; no fresh test inspection or silent removal occurred. DINO's broad pretraining and Flowers training-split retrieval-source exposure are also disclosed.

New teacher views are directly square-resized rather than the teacher's historical center-crop recipe. Corresponding source rectangles do not guarantee informative or correctly recognized detail crops. All classes participate in relative matching, including unlikely classes. Equal loss coefficients do not imply equal gradient norms.

The study fixes one recipe per arm and a narrow twenty-epoch student setup. Its internal comparison is controlled; it is not a comprehensive optimization of MobileNetV3 or a final choice of deployment model.

## 7. Verification, custody and closure

- All 12 fits completed 20 epochs / 1,700 updates; all 24 selected/last checkpoint tensors were read remotely, including last optimizer/RNG state and frozen-weight checks.
- Train-only teacher targets and saved-feature/head arithmetic were reconstructed remotely; all prediction metrics, final probability fusion, selected epochs, initial-state/order matching, paired joins and timings passed the package audit.
- The supervisor exited zero and owned live groups were absent before preservation.
- **1,158 payload files / 375,138,888 raw bytes** were archived. The **270,383,271-byte archive** was independently verified after transfer and extraction on the Mac. Local work used only bytes and JSON, not model/image/tensor execution.
- Exact instance **56207047** was stopped once after notification and verified by a fresh provider read as **Exited / Stopped**. It was not deleted or restarted.
- No test access, demo change, additional rental, new experiment or automatic promotion occurred.

Evidence: [retained summary](../../outputs/preservation/flowers102_view_transfer_56207047_20261016/retained/run/summary.json), [native audit](../../outputs/preservation/flowers102_view_transfer_56207047_20261016/retained/run/audit.json), [Mac custody receipt](../../outputs/preservation/flowers102_view_transfer_56207047_20261016/mac-readback.json), [provider Stop readback](../../outputs/flowers102/view_transfer_56207047_20261016/provider-stop-readback.json).

## 8. Conclusion and handoff

**Keep the measured view-matched improvement; retain C as a modest empirical candidate, not a proven correspondence-specific contribution.** This study met its development floor but did not establish the intended mechanism against D. No automatic next experiment or deployment promotion follows. Human review should distinguish useful accuracy improvement from the still-unresolved novelty and mechanism claim before authorizing further work or a frozen final evaluation.

**Affected rubric:** experimental design, implementation depth, reproducibility, critical discussion and attribution. These findings are evidence for those surfaces, not an institutional grade or submission approval.

**Verification status and self-review:** native package audit, independent destination byte readback, repeated JSON audit and an additional direct prediction-join/epoch-selection calculation agree. This is Main's self-review and automated evidence, not independent-person acceptance. Reporting/validation skills were used to separate observed results from interpretation and to keep denominators and causal limits explicit.

**Files produced:** this findings file, the methods and all-class appendix; execution/status/next-action/contribution/weekly records are updated separately. All older results and dirty worktree history remain intact. **Next handoff:** the three Markdown files to the Initiator for scientific review; existing A/B/C owners remain on hold.

