# Flowers 102: the two-batch numerical discrepancy is reproduced and explained

16 October 2026 · Main Supervisor · Completed diagnostic, not a new recognition experiment

## Outcome

**The evaluator’s change to parameter flags caused both reproduced numerical failures on the two tested batches. Restoring the original constructor flags restored exact historical outputs.** No checkpoint weights, photographs, inference formula, tolerance or driver were changed between the controlled evaluator variants.

The failed evaluator used batched matrix multiplication at the first detail projection; the parent and flag-restored evaluator used flattened matrix multiplication. The first captured tensor difference appeared at that projection. Before it, the rendered input, pooled encoder features and detail slice were identical.

This is a verified compatibility diagnosis for **two original twelve-image validation batches**, not a pass of the complete twelve-checkpoint validation gate. The original failed attempt remains failed. The protected test set stayed closed, no training occurred, and no new accuracy claim is made.

All unique diagnostic evidence was verified on the Mac before Stop. **Instance 56255665 is independently observed Exited/Stopped at 14:31:40 UTC**, not deleted. The reports were finished locally after that observation.

## 1. Question and finite scope

The preceding attempt reproduced all 12,240 saved validation decisions but exceeded the frozen numerical tolerance at two detail scores. This diagnostic asked whether a specific evaluator-only metadata change explained those violations. The preceding [source diagnosis](FLOWERS102_PARITY_SOURCE_DIAGNOSIS.md) had identified the change but had not run a model or demonstrated causality.

Only ordinary-distillation checkpoints **A17 and A43**, both selected at epoch 15, were used. Each was run on its exact original full batch, preserving image order and batch size. These are 24 distinct, already exposed validation photographs—not new evaluation data.

Three execution paths were compared:

| Path | Parameter flags | Execution function | Purpose |
|---|---|---|---|
| Parent | Original partial constructor map | Archived parent validation | Reproduce the saved reference |
| Failed evaluator | Every parameter flag false | Archived final evaluator | Reproduce the original failure |
| Restored evaluator | Original constructor map restored after the same loader | Same archived final evaluator | Isolate the flag change |

Every path ran twice without forward hooks, then once with tensor hooks and CPU operator tracing. That is **18 batch forwards, 216 repeated image predictions, 24 distinct images**. The restored path was admitted only after the parent passed, the failed path failed, and both repeatability and instrumentation checks were exact. No inconclusive run was retried.

## 2. Results against the original saved outputs

The unchanged rule is `abs(actual − reference) ≤ 1e-5 + 1e-5 × abs(reference)`, applied per scalar. Exact equality is stronger than this tolerance.

| Checkpoint | Parent | Failed evaluator | Flag-restored evaluator |
|---|---|---|---|
| A17, original batch 16 | All three output fields exact | One detail-score violation; final probabilities within tolerance | All three output fields exact |
| A43, original batch 85 | All three output fields exact | One detail-score violation; final probabilities within tolerance | All three output fields exact |

The three output fields are overview logits, pooled detail logits and final class probabilities. Each field contains 12 × 102 = 1,224 scalars per batch. **Every predicted class agreed with its saved reference in every path.** A tolerance failure did not become a recognition-label failure.

The two recreated violations are:

| Checkpoint / image | Score index, zero-based | Saved detail score | Failed-path detail score | Absolute difference | Allowed difference | Difference / allowance |
|---|---:|---:|---:|---:|---:|---:|
| A17 / 2802 | 56 | −0.1369540691 | −0.1369855404 | 0.0000314713 | 0.0000113695 | 2.7680 |
| A43 / 8179 | 69 | 0.4194319248 | 0.4194533825 | 0.0000214577 | 0.0000141943 | 1.5117 |

Maximum final-probability differences were 0.00000199676 for A17 and 0.000000283122 for A43. Both stayed within the existing tolerance. The restored path’s maximum differences were **zero** for all three output fields in both batches.

These numbers were independently recomputed from retained output/reference JSON after Stop, rather than copied only from the worker’s summary. See the [post-run JSON audit](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/outputs/flowers102/compatibility_56255665_20261016/postrun-json-audit.json).

## 3. What changed inside the calculation

The recorded detail input was `[12,9,576]`, with strides `[5760,576,1]`, storage offset 576 and `contiguous=false`. It is the nine-detail-view slice of a ten-view representation.

| Observation, both seeds | Parent | Failed evaluator | Restored evaluator |
|---|---|---|---|
| Parameter scalars carrying `requires_grad=true` | 953,474 | 0 | 953,474 |
| Evaluation / inference mode | Yes / yes | Yes / yes | Yes / yes |
| Gradient recording enabled | No | No | No |
| All BatchNorm modules in eval mode | Yes | Yes | Yes |
| Detail projection matrix operator | `aten::mm` | `aten::bmm` | `aten::mm` |
| Matrix operands | `[108,576] × [576,128]` | `[12,9,576] × [12,576,128]` | `[108,576] × [576,128]` |

The flags describe parameter metadata; retaining them **did not enable training**. All paths remained inside inference mode, with no backward call or optimizer step. Every before/after model-state digest was unchanged.

In the failed path, the first captured non-exact boundary was `detail_projection`. Rendered-input hashes, encoder output, detail-slice values and overview logits matched exactly. Subsequent attention, region logits and pooled detail logits differed slightly. In the restored path, all eight saved intermediate tensors, rendered-input hashes and final outputs matched the parent exactly. The parent/restored trace files were also byte-identical within each seed.

This observed dispatch difference is consistent with PyTorch’s pinned implementation: the relevant `matmul` folding decision checks the smaller operand’s gradient flag and layout. The documentation also warns that mathematically equivalent batched and unbatched floating-point calculations need not be bitwise identical. These sources explain the observed mechanism; the controlled local experiment, not the documentation alone, supplies the causal evidence. [PyTorch v2.11.0 matrix implementation](https://github.com/pytorch/pytorch/blob/v2.11.0/aten/src/ATen/native/LinearAlgebra.cpp) · [Numerical accuracy](https://docs.pytorch.org/docs/2.11/notes/numerical_accuracy.html).

The trace records ATen CPU-dispatch events and tensor values from CUDA execution. It does **not** identify the internal cuBLAS kernel algorithm or prove which individual low-level reduction produced each bit difference.

## 4. Reliability checks

- All six path/checkpoint combinations repeated exactly on their uninstrumented passes.
- All six instrumented passes matched their corresponding uninstrumented outputs exactly.
- Eighteen model-state before/after comparisons passed; checkpoint values were not changed.
- Six saved trace files were actually reopened remotely, checking all 48 tensors for shape, finite values and value hashes.
- Both native supervisors exited successfully and reaped their children. No live non-zombie process remained in the owned setup/diagnostic groups before preservation.
- All 230 remote payloads were verified at the Mac destination by count, size and SHA-256. The local post-Stop audit repeated those byte checks and recomputed the numerical comparisons without loading a tensor or photograph.
- The original scientific model, failed evaluator, protocol and protocol-lock hashes remain unchanged.

The generated control tests passed before release. They establish control behavior, not numerical equivalence; the native evidence above establishes the latter for these batches.

## 5. Preservation and shutdown

Destination: [Mac preservation directory](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/outputs/preservation/flowers102_compatibility_56255665_20261016).

| Item | Verified amount |
|---|---:|
| Unique remote payloads | 230 files |
| Uncompressed payload bytes | 10,481,901 |
| Compressed archive bytes | 5,749,937 |
| Native trace files / tensors | 6 / 48 |

Archive SHA-256: `d112757cc4802932dc7675b4ad5cdd027f0cd94a97af3927badd189d982efe54`.

Public inputs, runtime and checkpoint copies already verified on the Mac were not downloaded again. Unique traces, predictions, comparisons, source, controls, logs and receipts were retained. Local-only closeout material is inventoried separately beside the retained archive.

Custody was verified at 14:28:32 UTC. A Mac-side provider inspection returned HTTP 401, without a Stop attempt. Main then used the already authenticated provider page, issued one Stop with its confirmation, refreshed the page and observed exact instance 56255665 as **Current: Exited / Intended: Stopped** at 14:31:40 UTC. No Delete, restart or old-instance operation occurred. The [Stop record](/Users/virayatta/Atlas/projects/vlm_vs_specialized_image_classification/outputs/flowers102/compatibility_56255665_20261016/provider-stop-readback.json) is an operator transcription of the observed UI, not an API response.

## 6. What this does—and does not—settle

**Settled for these two batches:** the extra all-false flag reset is sufficient to reproduce the two observed violations on this host; restoring the parent map is sufficient to remove them exactly. No tolerance relaxation is needed to explain or correct these cases.

**Not settled:** parity for all twelve checkpoints and all 1,020 validation images under a corrected evaluation package. This diagnostic did not cover the other conditions or seed 29. It did not open any of the 6,149 test photographs, improve recognition accuracy, establish a new scientific contribution or validate an arbitrary hardware/software configuration.

The current driver differs from both historical runs. Because parent, failed and restored paths were compared on one fixed host and reproduced the expected patterns, a driver change was not required to produce or remove these discrepancies. This does not establish universal driver independence.

The next engineering step is a versioned, minimal evaluator correction that preserves constructor flags, followed by generated checks and a **separately authorized complete validation replay under the original tolerance**. Protected-test access remains a separate release decision after that gate. None of those next actions was automatically executed. The current bounded diagnostic is complete and its GPU is off.

## 7. Contribution, review and handoff

Affected rubric areas: controlled diagnosis, implementation verification, reproducibility, evidence-based interpretation and limitations. Main supplied the finite control implementation, execution, preservation, JSON audit and reporting. The systematic-debugging workflow led to a flag-only intervention and first-divergence tracing rather than changing the tolerance or retraining the model.

This is Main self-review, not an independent-person review or a claim of human authorship. Human review remains required for academic submission. Existing method attribution and prior negative results remain intact.

Files added/updated: the separate compatibility control directory, these findings, the [methods](FLOWERS102_PARITY_COMPATIBILITY_METHODS.md), the execution checkpoint, and compact project/status/next/contribution/weekly records. No original scientific code or result archive was edited. Next handoff: review the evidence and decide whether to authorize the minimal evaluation-package correction and later full replay.
