# Flowers 102 evaluator v2 — minimal flag repair ready

16 October 2026 · Main Supervisor · Package preparation, not native parity success

## Outcome

**The corrected evaluator package is built and verified for the complete
twelve-checkpoint validation replay.** It preserves the archived constructor's
exact parameter-flag map by name and keeps inference mode enabled. No training,
arithmetic change, reference replacement or tolerance relaxation was introduced.

All **47 distinct generated checks** pass in the preparation source and again
from the sealed package. Every archive member passes size/SHA readback. No GPU
was started, no provider/SSH action occurred, and no retained model or real
photograph was executed on the Mac. Protected test stayed closed.

The [two-batch diagnosis](FLOWERS102_PARITY_COMPATIBILITY_FINDINGS.md) remains
evidence for those two batches in the tested runtime. **The complete corrected
12 × 1,020 replay has not run or passed.** It is the next check, not another
model experiment. The original failed full gate remains failed and preserved.

## What changed

The Initiator requested the specific repair supported by the controlled
diagnosis, without another diagnostic campaign. V2 removes the evaluator-only
`model.requires_grad_(False)` call. It does not replace it with all-true flags or
an enabled-parameter-count test.

For each freshly constructed model, the evaluator captures `{parameter_name:
requires_grad}`. It requires the identical complete Boolean map after strict
checkpoint loading and evaluation-mode selection, after CUDA transfer, before
each forward batch, and at completion. A missing, extra, renamed or changed flag
is rejected. Native readbacks retain the constructor, post-load, post-device and
final maps, alongside the number of forward batches checked.

The original partial map is defined by the byte-pinned archived constructor,
not by a newly invented list. Parameter metadata is separate from gradient
recording: the existing `torch.inference_mode()` block remains intact, as do
`model.eval()`, BatchNorm evaluation and before/after state digests.

Only these three payloads differ from v1:

| File | Change |
|---|---|
| `experiments/flowers102_final_eval/native.py` | Remove reset; add exact named-map assertions and readback fields |
| `tests/flowers102_final_eval/test_native_admission.py` | Regression for original map, equal-count swaps, eval/inference and unchanged generated state |
| `experiments/flowers102_final_eval/RUN_GUIDE.md` | Identify package v2 and document correction, full replay and separate test-release gate |

The other **1,072 payloads are byte-identical**. This includes every checkpoint,
all twelve original validation-reference files, all 1,020 validation image byte
copies, initializer, parent model/preprocessing, protocol/lock, development
manifest, fusion/parity contracts, scoring, admission, launch and preservation
modules. The protocol ID remains `leaflab_flowers102_final_eval_v1`; v2 is an
evaluator-package revision, not a scientific protocol revision.

See the [exact source diff](../../outputs/flowers102/final_evaluation_flag_repair_20261016/v1-to-v2-source.diff)
and [payload comparison](../../outputs/flowers102/final_evaluation_flag_repair_20261016/revision-comparison.json).
The v1 archive/inventory and prior scientific/diagnostic reports retain their
original hashes. No failure record was overwritten.

## Verification performed

The test-first workflow first ran the corrected expectation against the old
evaluator: the generated-model test failed because the original named map had
been erased. After the minimal repair, all seven focused admission/native tests
passed. The new regression rejects two equal-sized parameters whose flags are
swapped despite an unchanged enabled-scalar count. It also rejects missing,
extra, renamed and non-Boolean map entries.

The generated forward check verifies gradients remain disabled, outputs carry
no gradients, the model and BatchNorm modules remain in evaluation mode, strict
loading rejects a missing state key, and generated state digests stay unchanged.
These are engineering assertions, not a CUDA numerical reproduction result.

| Completed verification | Result |
|---|---|
| Generated unit suite | 46 passed, 0 failures/errors/skips |
| Generated all-class/all-arm integration | 1 passed; complete sealing, three populations and fixed 20,000-replicate statistical audit |
| Same suite/integration from sealed package | 46 + 1 passed again; not 94 distinct tests |
| Native Mac entry-point refusals | 3; no output directory created |
| Protected-source open attempts | 0 |
| Real local checkpoint loads / image decodes | 0 / 0 |
| GPU/provider/SSH operations | 0 |

Generated checks used the existing Python 3.11.15 / PyTorch 2.11.0 CPU test
environment. They do not certify the separate pinned Linux/CUDA runtime or its
speed. The verification driver refuses protected-source reads and real project
checkpoint deserialization. Real validation images and checkpoint files were
handled only as original bytes; no new assets were downloaded.

Evidence: [red/green record](../../outputs/flowers102/final_evaluation_flag_repair_20261016/regression-red-green.json),
[source tests](../../outputs/flowers102/final_evaluation_flag_repair_20261016/tests.json),
[integration](../../outputs/flowers102/final_evaluation_flag_repair_20261016/integration.json),
[sealed-code verification](../../outputs/flowers102/final_evaluation_flag_repair_20261016/portable-verification.json),
[complete receipt](../../outputs/flowers102/final_evaluation_flag_repair_20261016/package-verification.json).

## Sealed deliverable

[Download/local archive](../../outputs/flowers102/final_evaluation_flag_repair_20261016/flowers102-final-evaluation-v2.tar.gz)
· [Run guide](../../outputs/flowers102/final_evaluation_flag_repair_20261016/package-v2/code/experiments/flowers102_final_eval/RUN_GUIDE.md)
· [Inventory](../../outputs/flowers102/final_evaluation_flag_repair_20261016/package-v2/inventory.json).

| Inventory item | Verified amount |
|---|---:|
| Selected checkpoints | 12 / 54,996,612 bytes |
| Original saved validation-reference files | 12 |
| Validation images, opaque byte copies | 1,020 |
| Inventoried payload | 1,075 files / 221,545,671 bytes |
| Archive members including inventory | 1,076 / 221,725,640 unpacked bytes |
| Compressed archive | 139,594,908 bytes |
| Protected-test images / labels | 0 / 0 |

Inventory SHA256:
`00f4b3643140d4633aaa367fa37a567338e7cb822bb9fd85d7dbbc7a758e4c5f`

Archive SHA256:
`764b192647c146ea4fe4e01daf472b6175af82134f8302cf7acfee71e32eeb9a`

Corrected native source SHA256:
`b4f59baae2632521824a321c69272c059665055e74808bf85c3a160951765a09`

The shipped authority template is false/unbound. The kit contains no installed
runtime, teacher cache, optimizer, training-image bytes or protected-test data.

## Next gate and decision boundary

On a separately admitted available GPU under fresh original-start limits, run
the complete fixed A/B/C/D × 17/29/43 validation queue: **12,240 checkpoint–image
predictions on 1,020 distinct already exposed photographs**. For every checkpoint
require original byte/provenance identity, exact saved predicted labels, correct
fusion, unchanged model state, and all branch logits/final probabilities under:

    abs(actual - reference) <= 1e-5 + 1e-5 * abs(reference)

References are the original retained outputs—not outputs produced by v2.
Exact floating-point equality is welcome but is **not** a new requirement.
No checkpoint, seed, epoch, image or failing scalar may be omitted or replaced.
The added named-map receipts must agree; batch12 over 1,020 images should record
85 checked forward batches per checkpoint.

No old stopped instance is restarted and no closed clock is reused by this
preparation. The latest saved diagnostic closeout remains instance 56255665
Exited/Stopped at 14:31:40 UTC; it was not contacted again here. Full validation
success would establish reproduction, not independent recognition performance.
Protected-test release remains a **separate human decision after that success**.
Preserve and Stop within the admitted bounds; do not idle compute for approval
or local writing, silently retry, or change the tolerance if the gate fails.

## Review, limitations and records

Main performed the combined source/verification self-review; A/B/C remain on
hold. There is no independent-person acceptance claim. The test-first workflow
made the regression precede the repair; the verification workflow required sealed
code and archive readback before declaring package readiness.

Affected rubric surfaces: implementation correctness, reproducibility,
methodological validity and critical reporting. This correction adds no learned
method, accuracy gain, novelty evidence or institutional approval. The relative
transfer mechanism question and existing subject/duplicate/pretraining limits
remain unchanged. The tomato demo is unchanged.

Files changed: the three source payloads listed above, the new local build/diff/
verification records and this readiness note; compact project checkpoint,
status, decisions, next actions, source-of-truth, risks/open questions, rubric,
contribution and weekly records were updated without removing history.
Next handoff: review this ready package, then obtain fresh bounded execution
authority for the full validation gate. No further model experiment is proposed.
