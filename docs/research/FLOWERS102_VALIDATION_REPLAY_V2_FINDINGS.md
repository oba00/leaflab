# Flowers 102: corrected evaluator passes the complete validation replay

16 October 2026 · Main Supervisor · Reproduction result, not a new recognition experiment

## Outcome

**The corrected evaluator reproduced every original saved validation output across all twelve checkpoints.** All **12,240 predicted labels** matched, and all **3,745,440 compared numerical values** were exactly equal to their original references. There were zero violations of the unchanged numerical tolerance.

Exact equality was an observed result, **not a stricter acceptance rule introduced after the diagnosis**. The required rule remained:

    abs(actual - reference) <= 1e-5 + 1e-5 * abs(reference)

The full gate now passes; the earlier failed package remains preserved as a failed attempt. No model was retrained, no weights or reference outputs were replaced, and no inference arithmetic or tolerance was changed.

**Instance 56263010 was verified Exited/Stopped at 15:50:33 UTC**, after verified Mac custody. It was not deleted or restarted. All 6,149 protected-test photographs remained outside this run. The report was finished locally after shutdown.

Evidence: [native success receipt](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/outputs/preservation/flowers102_final_evaluation_v2_56263010_20261016/retained/parity/run/parity.json), [local JSON recomputation](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/outputs/preservation/flowers102_final_evaluation_v2_56263010_20261016/local-parity-audit.json), [provider shutdown record](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/outputs/preservation/flowers102_final_evaluation_v2_56263010_20261016/provider-stop-readback.json).

## 1. What was checked

The queue retained the twelve selected Compact checkpoints from the completed view-transfer study:

- A: ordinary output distillation.
- B: view-matched distillation.
- C: relative-transfer candidate.
- D: disrupted-relative control.

Each condition retained seeds 17, 29 and 43, its original selected epoch and its exact checkpoint bytes. Each was replayed on the same 1,020 already exposed validation photographs, covering all 102 classes. The 12,240 checkpoint–photograph records are **not 12,240 distinct photographs**.

For every record, the replay checked the predicted class, both 102-class branch-logit vectors and the 102-class final probability vector. Probability fusion and checkpoint/image provenance were also verified. Every checkpoint retained unchanged before/after model-state digests.

This was inference-only reproduction. It added zero training fits, zero optimizer steps, zero new teacher observations and zero test predictions.

## 2. Every checkpoint passed

Maximum differences below are absolute differences from the original saved references. “Map batches” is the number of forward batches with the exact named constructor-flag map verified.

| Arm | Seed | Matching labels | Max overview difference | Max detail difference | Max probability difference | Map batches | Gate |
|---|---:|---:|---:|---:|---:|---:|---|
| A | 17 | 1,020 / 1,020 | 0 | 0 | 0 | 85 / 85 | Pass |
| B | 17 | 1,020 / 1,020 | 0 | 0 | 0 | 85 / 85 | Pass |
| C | 17 | 1,020 / 1,020 | 0 | 0 | 0 | 85 / 85 | Pass |
| D | 17 | 1,020 / 1,020 | 0 | 0 | 0 | 85 / 85 | Pass |
| A | 29 | 1,020 / 1,020 | 0 | 0 | 0 | 85 / 85 | Pass |
| B | 29 | 1,020 / 1,020 | 0 | 0 | 0 | 85 / 85 | Pass |
| C | 29 | 1,020 / 1,020 | 0 | 0 | 0 | 85 / 85 | Pass |
| D | 29 | 1,020 / 1,020 | 0 | 0 | 0 | 85 / 85 | Pass |
| A | 43 | 1,020 / 1,020 | 0 | 0 | 0 | 85 / 85 | Pass |
| B | 43 | 1,020 / 1,020 | 0 | 0 | 0 | 85 / 85 | Pass |
| C | 43 | 1,020 / 1,020 | 0 | 0 | 0 | 85 / 85 | Pass |
| D | 43 | 1,020 / 1,020 | 0 | 0 | 0 | 85 / 85 | Pass |

Each checkpoint contributes 1,020 × 102 × 3 = 312,120 numerical comparisons. Across twelve checkpoints the total is 3,745,440; none differed. Each named map has 148 parameter entries, of which 65 carry enabled flags. Acceptance compares the **entire map by name**, not those counts. All 1,020 forward-batch map checks passed.

The [native readbacks](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/outputs/preservation/flowers102_final_evaluation_v2_56263010_20261016/retained/parity/run/native-readbacks.json) retain original selected epochs, checkpoint hashes, all four map snapshots, state digests, timings and memory observations. The [local audit](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/outputs/preservation/flowers102_final_evaluation_v2_56263010_20261016/local-parity-audit.json) independently recomputes numerical differences from saved JSON using the same Main agent, not an independent person.

## 3. What this resolves

The [earlier controlled diagnosis](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/docs/research/FLOWERS102_PARITY_COMPATIBILITY_FINDINGS.md) isolated the evaluator-only all-false parameter-flag reset as the cause of the two observed failures on their original batches. Restoring the constructor map restored those batches exactly.

The current result extends successful **output reproduction** to the complete frozen twelve-checkpoint validation set in this runtime. It supports carrying forward package v2 without retraining or relaxing the gate.

This run did not repeat operator tracing or separately manipulate every possible runtime factor. It does not establish universal hardware/compiler/kernel equivalence. The earlier causal diagnosis and this complete replay are complementary evidence, not interchangeable experiments.

## 4. What has not changed scientifically

The prior validation recognition results and their limits remain unchanged because every prediction is unchanged. The [original all-seed findings](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/docs/research/FLOWERS102_VIEW_TRANSFER_FINDINGS.md) remain the source for recognition performance and B−A, C−A, C−B and C−D comparisons.

This evaluator correction is **not another accuracy improvement**, a new learned method or evidence resolving the relative-transfer mechanism. Ordinary distillation and view-matched supervision retain their established-work attribution. The C/D interpretation, repeated validation exposure, pretraining exposure and duplicate/subject limitations remain.

The protected-test evaluation is still pending. This run fulfills its validation-reproduction prerequisite but does not authorize test release. No test admission or scoring directory was created, and no test data were transferred to this host. The tomato demo is unchanged.

## 5. Preservation and shutdown

[Verified Mac archive](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/outputs/preservation/flowers102_final_evaluation_v2_56263010_20261016):

| Item | Verified amount |
|---|---:|
| Unique remote payload files | 69 |
| Uncompressed payload bytes | 84,070,311 |
| Archive members including inventory | 70 |
| Compressed archive bytes | 35,457,554 |
| Native checkpoint readbacks | 12 |
| Retained prediction rows | 12,240 |

All destination counts, sizes and SHA-256 values matched. The preserved payload includes predictions, native maps/state/provenance receipts, logs, source, operators, authority and execution claims. The unchanged public images, runtime and checkpoint copies were not downloaded again; the original sealed kit and checkpoint archive already remain on the Mac.

Archive SHA-256: `851a1a44fd3bd555eb0134321c59a0dddbdb412f8aeef3915c36d48ac98f1791`.

The [custody receipt](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/outputs/preservation/flowers102_final_evaluation_v2_56263010_20261016/mac-readback.json) preceded the explicit inventory/destination notification and single Stop. The provider was independently read after that action until Current Status=Exited and Intended Status=Stopped. No Delete was performed; retained stopped storage is not a guarantee of future restart.

## 6. Review and handoff

Affected rubric surfaces: implementation correctness, reproducibility, valid evaluation and critical interpretation. This is Main self-review; A/B/C remain on hold. No independent-person acceptance, institutional approval, grade or novelty claim is made.

Files added: exact-host execution controls/authority, immutable remote result archive and readbacks, local JSON audit, this findings report and [methods](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/docs/research/FLOWERS102_VALIDATION_REPLAY_V2_METHODS.md), plus compact project records. No scientific package file changed during execution.

Assumptions: the archived constructor, selected-checkpoint identities and original saved references are authoritative. The full fixed set was included; no seed, image or failing coordinate was omitted.

**Handoff:** review the completed reproduction evidence. Protected-test release remains a separate decision; no GPU is left running, no automatic restart or new experiment is queued.
