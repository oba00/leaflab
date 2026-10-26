# Flowers 102 final evaluation: validation labels reproduced, numerical gate failed

16 October 2026 · Main Supervisor · Attempt 1 · Instance 56251240

## Outcome

**The final test did not run.** All 12,240 validation predictions from the twelve frozen checkpoints reproduced their saved class labels exactly, but two internal detail-logit values exceeded the numerical tolerance fixed before execution. The evaluator therefore failed its validation gate and left the protected test closed.

This is an engineering reproducibility failure, **not evidence that the recognition improvement disappeared** and not a held-test result. The cause of the numerical difference is not established. No tolerance was relaxed, no checkpoint was replaced, and no native retry was made.

The complete failure evidence was copied to the Mac and checked file by file before the GPU was stopped. The provider subsequently showed exact instance **56251240: Current Exited, Intended Stopped**, observed at 13:43 UTC (21:43 Shanghai). It was not deleted. Full custody details appear below.

## 1. What was actually evaluated

The approved sequence was validation first, then the frozen test only if validation passed. This attempt completed the forward passes for all four retained conditions and all three seeds:

- **A — ordinary:** ordinary teacher-output distillation.
- **B — view_matched:** corresponding-view teacher supervision.
- **C — relative:** view matching plus the proposed relative objective.
- **D — disrupted:** the relative-objective pairing control, retaining correctly matched view supervision.

Each checkpoint saw the same 1,020 already-exposed validation photographs, ten per class. There was no new training, teacher execution, checkpoint selection, test inference, or model promotion. The twelve models evaluated here are the selected checkpoints from the completed [view-transfer experiment](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/docs/research/FLOWERS102_VIEW_TRANSFER_FINDINGS.md), not twelve fresh fits.

## 2. All twelve class predictions reproduce the previous results

The following values are a **validation replay**, not new independent confirmation. “Probability difference” is the largest absolute difference from the corresponding saved 102-class probability vector. Every final probability passed the fixed tolerance. “Violations” counts internal detail-logit scalars outside that tolerance.

| Condition | Seed | Selected epoch | Correct | Validation accuracy | Maximum probability difference | Detail-logit violations |
|---|---:|---:|---:|---:|---:|---:|
| A — ordinary | 17 | 15 | 891/1,020 | 87.3529% | 1.996756e-6 | 1 |
| B — view_matched | 17 | 20 | 931/1,020 | 91.2745% | 6.556511e-7 | 0 |
| C — relative | 17 | 18 | 946/1,020 | 92.7451% | 4.470348e-7 | 0 |
| D — disrupted | 17 | 18 | 944/1,020 | 92.5490% | 5.066395e-7 | 0 |
| A — ordinary | 29 | 10 | 917/1,020 | 89.9020% | 1.102686e-6 | 0 |
| B — view_matched | 29 | 20 | 951/1,020 | 93.2353% | 8.940697e-7 | 0 |
| C — relative | 29 | 20 | 953/1,020 | 93.4314% | 7.152557e-7 | 0 |
| D — disrupted | 29 | 20 | 954/1,020 | 93.5294% | 4.172325e-7 | 0 |
| A — ordinary | 43 | 15 | 898/1,020 | 88.0392% | 2.086163e-6 | 1 |
| B — view_matched | 43 | 19 | 940/1,020 | 92.1569% | 4.172325e-7 | 0 |
| C — relative | 43 | 20 | 946/1,020 | 92.7451% | 4.768372e-7 | 0 |
| D — disrupted | 43 | 19 | 945/1,020 | 92.6471% | 4.172325e-7 | 0 |

Every model had **zero changed predicted labels** and an unchanged model-state digest before versus after inference. All 1,248,480 overview-logit values were exactly equal to their references. The 102-class appendix reports every class rather than selecting favorable examples.

| Condition | Seed 17 | Seed 29 | Seed 43 | Mean of three seeds |
|---|---:|---:|---:|---:|
| A — ordinary | 87.3529% | 89.9020% | 88.0392% | 88.4314% |
| B — view_matched | 91.2745% | 93.2353% | 92.1569% | 92.2222% |
| C — relative | 92.7451% | 93.4314% | 92.7451% | 92.9739% |
| D — disrupted | 92.5490% | 93.5294% | 92.6471% | 92.9085% |

Because each validation class contains exactly ten photographs, micro accuracy and macro recall agree here. They must not be assumed equal on the planned, unequally balanced test population. Three-seed means describe separate recognizers, not a voting ensemble or 3,060 independent photographs.

## 3. The exact numerical failure

The frozen rule is:

    abs(actual − reference) <= 1e-5 + 1e-5 × abs(reference)

All three 102-value fields—overview logits, detail logits and final probabilities—are compared for every checkpoint–photograph record. That is **3,745,440 scalar comparisons** across 12,240 prediction records. Exactly two scalars exceed the rule in the post-Stop JSON reconstruction:

| Checkpoint | Validation image ID | True class index | Score class index | Actual detail logit | Reference detail logit | Absolute difference | Allowed difference |
|---|---:|---:|---:|---:|---:|---:|---:|
| A17 | 2802 | 55 | 56 | -0.13698554039001465 | -0.13695406913757324 | 3.147125244140625e-5 | 1.1369540691375733e-5 |
| A43 | 8179 | 61 | 69 | 0.41945338249206543 | 0.4194319248199463 | 2.1457672119140625e-5 | 1.4194319248199464e-5 |

Class indices are zero-based. The failing score coordinate is not necessarily the predicted class. Neither discrepancy changed its final predicted label. The largest final-probability difference anywhere was **2.086162567138672e-6**.

Some larger absolute detail-logit differences still pass because the rule includes a relative term. A maximum absolute difference by itself is therefore not the failure criterion.

The native comparator stops at its first failing comparison. All twelve forward files had already been produced and sealed; the later JSON-only audit inspected the complete set and identified both violations. It did not replay a model or change the gate.

## 4. What remains true about the validation comparison

The paired correction/regression counts below are unchanged from the saved predictions. A correction means the left-hand method is correct and the right-hand method is wrong; a regression is the reverse.

| Contrast | Seed | Corrections | Regressions | Net correct | Accuracy difference (percentage points) |
|---|---:|---:|---:|---:|---:|
| B-A | 17 | 54 | 14 | +40 | +3.9216 |
| B-A | 29 | 52 | 18 | +34 | +3.3333 |
| B-A | 43 | 61 | 19 | +42 | +4.1176 |
| C-A | 17 | 68 | 13 | +55 | +5.3922 |
| C-A | 29 | 53 | 17 | +36 | +3.5294 |
| C-A | 43 | 65 | 17 | +48 | +4.7059 |
| C-B | 17 | 27 | 12 | +15 | +1.4706 |
| C-B | 29 | 15 | 13 | +2 | +0.1961 |
| C-B | 43 | 18 | 12 | +6 | +0.5882 |
| C-D | 17 | 4 | 2 | +2 | +0.1961 |
| C-D | 29 | 1 | 2 | -1 | -0.0980 |
| C-D | 43 | 11 | 10 | +1 | +0.0980 |

Mean validation differences remain B−A **+3.7908**, C−A **+4.5425**, C−B **+0.7516**, C−D **+0.0654** percentage points. C−D changes sign across seeds and remains unresolved as a pairing-specific mechanism claim. These are the same exposed validation findings, not four newly confirmed test effects. No test confidence interval, significance finding, or equivalence claim exists.

## 5. What the failure does and does not establish

**Established:** the pinned models loaded, completed validation inference, preserved their state, reproduced every predicted class, and differed numerically in the detail branch. The final gate correctly refused to release the test.

**Not established:** why the two internal values differ. Floating-point reduction or execution-path differences are possible explanations, but saved scalar differences alone cannot identify a GPU, driver, kernel, gradient-setting or batch-order cause. Exact overview logits and stable decisions narrow the issue; they do not prove the full pipelines numerically equivalent.

**Not done:** held-test admission, protected-file staging or reading, 6,149-image inference, the 6,145/6,111 overlap sensitivities, final metric scoring, or bootstrap uncertainty. Historical data-quality intake predates this attempt; “test unopened in this attempt” does not erase that documented exposure history.

There was no hidden retry, altered precision, threshold/tolerance adjustment, omitted seed, replacement checkpoint, or rescue experiment. The tomato demo and earlier result archives were left unchanged.

## 6. Preservation and GPU closeout

[Mac custody receipt](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/outputs/preservation/flowers102_final_evaluation_56251240_20261016/mac-readback.json) verifies:

| Item | Verified quantity |
|---|---:|
| Unique remote payload files | 68 |
| Payload bytes | 83,418,796 |
| Archive members including inventory | 69 |
| Compressed archive bytes | 35,447,284 |
| Validation prediction files / records | 12 / 12,240 |
| Native checkpoint/state readbacks | 12 |
| Protected-test prediction files | 0 |

Destination: [preservation folder](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/outputs/preservation/flowers102_final_evaluation_56251240_20261016). The archive preserves predictions, native readbacks, failure and exit records, setup/runtime/source/package evidence, authority, operators and logs. Already-preserved selected checkpoints remain in the immutable local evaluation kit; public image/runtime assets were not copied again into the result archive.

Archive SHA256:

    8539dea2cc96a394a869691f2fed71c45dd4b5f4b6f4198b3f467b78e690865e

All archived payload counts, sizes and SHA256 values were checked after extraction. Unique local post-Stop diagnostics, report files and operators are separately inventoried in the closeout supplement, preserving the original archive unchanged.

[Provider Stop readback](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/outputs/preservation/flowers102_final_evaluation_56251240_20261016/provider-stop-readback.json) records one confirmed Stop and a fresh independent provider-page read showing Exited/Stopped. The instance was not left on for this local writing. No automatic restart or follow-up run is scheduled.

## 7. Decision and remaining work

**Close this attempt as safely preserved but scientifically incomplete.** Keep the test closed. Retain the stronger validation methods as candidates, without promoting them to test-confirmed results.

The next useful step is a bounded compatibility diagnosis of the detail-logit replay discrepancy, followed by a reviewed recovery decision before any new native execution. Such work must preserve this failed attempt and the original protocol, identify its own authority and resource window, and must not tune tolerance against protected outcomes. No such rerun is launched or implicitly approved by this report.

## Evidence, limitations and review

Primary evidence: [sealed validation predictions](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/outputs/preservation/flowers102_final_evaluation_56251240_20261016/retained/parity/run/predictions/seal.json), [native readbacks](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/outputs/preservation/flowers102_final_evaluation_56251240_20261016/retained/parity/run/native-readbacks.json), [failed exit](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/outputs/preservation/flowers102_final_evaluation_56251240_20261016/retained/parity/run/exit.json), [complete numeric diagnostic](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/outputs/preservation/flowers102_final_evaluation_56251240_20261016/parity-diagnostic.json), [paired/class reconstruction](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/outputs/preservation/flowers102_final_evaluation_56251240_20261016/closeout-analysis.json), and the custody/Stop receipts above.

Supporting documents: [methods](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/docs/research/FLOWERS102_FINAL_EVALUATION_METHODS.md), [all-class replay appendix](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/docs/research/FLOWERS102_FINAL_EVALUATION_CLASSES.md), [unchanged protocol v1](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/docs/research/FLOWERS102_FINAL_EVALUATION_PROTOCOL.md).

Affected rubric areas: controlled experimental design, implementation, reproducibility, result integrity and critical discussion. Main performed source/evidence self-review, not independent-person scientific acceptance. Prior-method attribution, repeated validation exposure, unknown subject dependence and broad-pretraining exposure remain as documented in the original methods. This attempt establishes no novel method, final-test gain, deployment recommendation, institutional approval or grade.

Files changed for closeout: this report, the methods and class appendix, local JSON diagnostics/custody supplement, the execution checkpoint and additive project records. Scientific package, protocol, checkpoint bytes and earlier reports were not revised. Next handoff: Initiator review of the retained failure and the separately scoped recovery question.
