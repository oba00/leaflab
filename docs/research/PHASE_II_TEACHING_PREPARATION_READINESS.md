# Teaching preparation revision — source verified, GPU run not authorized

17 October 2026 · Main-only source implementation; A/B/C hold

## Outcome

The approved conservative optimization is implemented and **139 generated checks pass**. The previous pilot used CUDA for teacher and student computation; repeated CPU image preparation was its largest timed bucket, not evidence of CPU training. The revised code additionally rejects native model/gradient/optimizer-moment placement outside CUDA. No GPU was restarted or rented, no scientific inputs were executed on the Mac, and native speedup remains unmeasured.

The [approved design](../superpowers/specs/2026-10-17-teaching-preparation.md) preserves every scientific setting. The [sealed source-only revision](../../outputs/phase_ii/teaching_preparation_20261017/preparation-v2-source.tar.gz) is portable but is **not an execution release**. Its authority template remains explicitly unapproved. The original v1 package and archived results are unchanged.

## Implemented changes

| Waste or risk | Source change | Equivalence / fairness safeguard |
|---|---|---|
| Repeated JPEG decode, crop and bilinear resize | Cache exact resized RGB uint8 views in a bounded in-memory LRU | Row provenance, geometry, flip, view kind and transform version in key; original float32 normalization order retained; no disk/input duplication |
| Preparing all sixteen candidate views for recognition-only probes | Prepare only ten recognition views | Same probe population, labels, order, chunk size and float64 losses |
| Preparing an unused placeholder probe on ordinary updates | Keep validated batch metadata but do not materialize unused pixels | Probe access fails if no feedback probe was prepared |
| Rebuilding random teaching inputs for diagnostic feedback | Reuse the paid teaching adapter and attach only probes | Teaching preparation/transfers charged before diagnostic work; probes cannot warm the training cache |
| Repeated host-to-device input/target transfers across temporary branches | Stage detached adapter-owned tensors once, reuse recognition stacks | Created outside inference mode; no learner feature/output caching; forward batch sizes, gather order and losses unchanged |
| Accidental CPU model work | CUDA-only model/buffer checks and committed-update gradient/moment audits | CPU scalar AdamW step counters allowed; first-update and endpoint placement receipts added |

The cache is capped at10GiB and reduced when OS-reported available RAM would leave less than4GiB headroom. Full train flip-state plus validation resized uint8 coverage is about9.52GB (8.87GiB), excluding transient normalized batches and other process memory; this is an analytical storage count, not a measured peak. Every independent endpoint starts cold. Probe pixels bypass the reusable cache, preventing excluded random diagnostics from subsidizing later method preparation. Continuations start cold too and pay actual preparation misses; future cost results must disclose this conservative lifecycle rather than assume uninterrupted warm-cache timing. Admission headroom is not a guarantee against unrelated memory pressure.

Input bytes are verified at admission and decoded/hash-checked on cache miss. Cached pixels pin those admitted bytes; the code does not repeatedly reread the same file on a hit. Inputs must remain immutable during the admitted run. All validation and train cache identities remain separate.

## GPU versus CPU

Archived v1 native entry rejects absent CUDA and constructs the student with `.cuda()`; teacher/head placement and input transfers use CUDA. The native student peak was2,860,223,488allocated bytes and3,374,317,568reserved bytes. This confirms GPU allocation, **not** a sustained utilization percentage. The retained source and successful native model operations establish GPU model execution; no claim of continuous4090 saturation is made.

Intentional CPU work remains: image decoding/cropping/normalization, small controller fits, reporting and checkpoint serialization. Moving resize/normalization toGPU, changing feature/probe forward batching, mixed precision, compilation, batch size, optimizer, schedule or feedback frequency was not approved and was not done. Cache storage does not imply the model trains onCPU.

## Other work reviewed and retained

- 4,221temporary optimizer/probe steps per complete trajectory are required by the frozen measurement design, not accidental duplicate training.
- Full learner-state forks, RNG restoration, state digests, finite-value checks and checkpoint readbacks are expensive but scientifically required; none was removed.
- Teacher extraction and readback, chronological refits, same-seed numerical diagnostics, shadow assessments and all declared validation curves remain intact.
- Features depend on the current learner and must be recomputed. Tests explicitly reject treating cached inputs as permission to cache changing features.
- Initialization, synchronous file writes, controller fits and transfer/synchronization overhead can still consume time. This revision does not claim to eliminate all overhead or establish a full-queue completion estimate.

## Verification and source custody

Test-first checks initially failed on seven missing optimization interfaces; the memory-budget check also failed before implementation. Final proportional suite: `tests/teaching_pilot`, `tests/teaching_profile`, `tests/teaching_policy_v2`, `tests/teaching_policy` — **139 passed in33.52s** using the existing local test environment, no installation. All fixtures use artificial pixels and tiny randomly initialized networks, not retained images or trained models.

The new checks establish bit-for-bit normalized-input equality against the literal original expression at sizes2,17,224; exact crop/flip/coordinate equivalence; immutable bounded eviction; stale-identity rejection; no unused/probe candidate preparation; reuse of teaching storage; recognition reuse after inference-mode access; identical generated losses, gradients and AdamW-updated parameters; no stale learner features; cold-per-trajectory integration; and CPU rejection by native placement guards. Existing replay, failure restoration, leakage, metric, checkpoint and full generated-run checks remain passing.

No native CUDA equivalence/performance test was run for this revision. Actual4090 throughput, complete-path timing after feedback begins, GPU utilization, CUDA parity and new peak memory remain release gates for a separately approved bounded admission. A short capacity test must not again substitute for whole-queue feasibility, including teacher work, all twelve endpoints, any cost continuation, backup and shutdown.

Byte comparison confirms frozen `contracts.py` and historical `teaching_profile`, `teaching_policy`, `teaching_policy_v2` source are unchanged. The revision contains100payloads /1,988,963bytes (93unchanged baseline payloads, five replaced, two added). Compressed source archive553,465bytes, SHA256 `5da09cbe3fa5419fb7f92d0433bcfb338903b12c982a0eef7b82b774bb440771`; all source payload counts/sizes/hashes and archive members verified. Config, population, input pins, requirements and unapproved authority template are byte-identical to v1. [Verification receipt and changed-file hashes](../../outputs/phase_ii/teaching_preparation_20261017/source-verification.json).

Editable source remains in the existing isolated workspace at `/Users/virayatta/.codex/worktrees/leaf-reference-preparation/vlm_vs_specialized_image_classification`. No merge, push, worktree deletion or unrelated-file cleanup was performed.

## Review and handoff

Files changed: pilot `images.py`, `native.py`, `adapter.py`, `runner.py`, README; new `devices.py` and generated `test_preparation.py`; approved design/plan, source-only package/receipt, reporting and compact records. No source change is applied to the completed native run or used to revise its measured timings.

Affected rubric areas: implementation effort, technical depth, methods integrity and reproducibility. Evidence: [pilot findings](PHASE_II_TEACHING_POLICY_PILOT_FINDINGS.md), archived timing/source, generated test output and byte-verification receipt. Assumptions/limitations are stated above; no speedup, new scientific result, novelty or independent-person approval is claimed. Main combined self-review found the loss, view counts, batch sizes, RNG/split/metric boundaries and cost-cache isolation preserved. The debugging/design/test-first/verification workflows shaped those safeguards; reports independently separate measurement, selection, recognition and cost.

Next handoff: human review of this source revision and the negative/partial pilot evidence. GPU execution, restart, rental or another scientific run requires fresh bounded authority. No new automation is created or implied.
