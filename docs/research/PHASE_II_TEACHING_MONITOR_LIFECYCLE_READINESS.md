# Teaching monitor lifecycle repair — local readiness

18 October 2026 · Main only · A-047 · A/B/C hold

The requested local repair is complete and packaged. **281 affected tests pass;
two Linux-only tests are explicitly skipped on this Mac.** Packaged monitor code
passes122 focused tests with the same two skips. No GPU was contacted, restarted,
rented or used, and no new native attempt or automation was created.

## Cause and repair

The [preserved failure](PHASE_II_TEACHING_GPU_CHECK_FINDINGS.md) records an exact
worker generation with empty argv and sampled state R,0.350seconds after its
receipt was written. The old monitor only reconciled Z-state teardown. New tests
first reproduced that rejection; the repair no longer treats either R/Z state or
a receipt as proof of successful exit.

The monitor opens a Linux pidfd while the strictly identified worker is blocked
on the admission socket, rechecks identity and keeps that descriptor until
terminal cleanup. Empty argv, disappearing procfs fields or a disappearing GPU
context enter a bounded two-second reconciliation. Every still-observable
identity field must match; the bound pidfd must confirm termination, followed
by a fresh NVIDIA process query confirming absence. Changed generations,
namespaces, commands, parents, competing processes, inaccessible metadata and
persistent uncertainty remain failures. No automatic retry was added.

GNU timeout remains the responsible parent and independent hard deadline guard.
The controller reaps it and records its status in a per-case exit receipt.
Exit0 plus a matching complete result receipt, correct source/case/mode/worker
identity and absence of a failure record are required before acceptance.
The study wrapper now uses the same receipt check and its packager rejects the
superseded v9 monitor.

This division follows [Linux pidfd documentation](https://man7.org/linux/man-pages/man2/pidfd_open.2.html):
polling observes termination, while waiting for a nonchild's exit status is not
provided by that handle. The existing parent structure was checked against local
GNU `gtimeout --help`, including timeout124, internal-failure125 and propagated
child exit status. No additional supervisor or scientific worker was introduced.

## Verification

| Evidence | Result and boundary |
|---|---|
| Original focused baseline |84passed before edits |
| Regression red/green |R/empty race reproduced; missing termination, wrong receipt and fresh-query race rejected after repair |
| Full affected suite |281passed,2Linux-only skips,37.84s; one pre-existing generated scheduler warning |
| Packaged monitor suite |122passed,2Linux-only skips,3.66s; imports asserted to come from sealed bundle |
| Sealed generated check |Six fresh tiny workers, four exact A/A and A/B comparisons, six verified state readbacks and successful exit receipts |
| Sealed generated study |12tiny endpoints and3continuations; expected negative hurdle outcome retained, not real recognition evidence |
| Byte/JSON audit |Every payload of scientificv1/v2, oldv9, newv10 and studyv2 verifies; full33-member runner archive readback matches |

Counts overlap and are not summed. Tests use generated fixtures, synthetic
procfs/NVIDIA responses and real local pipes, sockets, subprocesses and GNU
gtimeout. No real image, pretrained model, retained tensor or checkpoint was
executed on Mac. A first packaged-test command had an invalid Python path
separator; it was corrected, and the final sealed test explicitly asserts its
module paths. This was a test invocation issue, not a further source change.

The Docker CLI is installed but its local daemon is not running. Therefore real
Linux pidfd/procfs integration and actual CUDA teardown are **not yet verified**.
The two skipped tests are metadata-only tests for a direct child and the actual
GNU-timeout/grandchild topology; both must pass on an authorized Linux host
before native admission. Mac fixture success is not native clearance.

## Frozen science and deliverables

The98-file scientificv1 and100-file preparationv2 packages are byte-identical.
The full176-case manifest remains
`5cd06f2217b833cdba413e58d04b5401c216d3382d5b579a6cf82bb0ac109572`.
No loss, model, optimizer, RNG, image preparation, batch, epoch, seed, split,
metric, device or precision setting changed. Existing raw custody archives and
failed attempts remain immutable; historic CUDA comparisons are not new results.

- [Runner v10 source verification](../../outputs/phase_ii/teaching_gpu_check_20261017/package-runner-v10-lifecycle/source-verification.json):32payloads/904,625B;
  inventory`682b01247975b96ca6d4063e388a13591bd2a58ed0f05712fb5fe68be8f38f2e`.
- [Study v2 inventory](../../outputs/phase_ii/teaching_gpu_check_20261017/package-study-v2-lifecycle/bundle/INVENTORY.json):48payloads/958,897B;
  inventory`6187e72d03e9801e57313e58e036928db7c90d02467f6d3a37d7afe0ec83bbb7`.
- [Combined verification](../../outputs/phase_ii/teaching_gpu_check_20261017/lifecycle-v10-verification.json),
  [full tests](../../outputs/phase_ii/teaching_gpu_check_20261017/lifecycle-v10-final-tests.xml),
  [sealed tests](../../outputs/phase_ii/teaching_gpu_check_20261017/lifecycle-v10-sealed-tests.xml),
  [implementation plan](../superpowers/plans/2026-10-18-teaching-monitor-lifecycle.md).

Changed implementation files in the existing isolated worktree:
`tools/teaching_gpu_check/{lifecycle.py,telemetry.py,context_binding.py,run.py,README.md}`;
`tools/teaching_study/{worker.py,seal.py}`. Tests add lifecycle, exit-reconciliation
and exit-status coverage and update monitor/context/path/packager fixtures.
The study worker change is receipt metadata only. Source stays in the managed
worktree and new local sealed packages; nothing was committed, pushed or merged.

## Self-review, limitations and next handoff

Main performed the combined review: strict admission, fd cleanup, parent status,
bounded uncertainty, foreign GPU detection, late monitor failures, receipt
identity, study packaging and frozen-source bytes. Review found and closed a
fresh-query race during exit wait, with a failing regression before repair.
This is Main self-review, not independent-person approval. Debugging/test-first
workflows guided the regression and verification sequence.

Affected rubric: implementation depth, reproducibility and honest evaluation;
no scientific benefit, originality, grade or institutional approval claim.
Human review remains required for submission. Whole-study speedup and duration
remain unknown because the previous native timing/trace/forecast gate failed.

Next handoff: ready for a separately authorized bounded Linux/GPU validation,
not automatic full-study execution. No restart or rental is authorized now.
Previously stopped56424804 remains the last independently verified provider
state; no fresh provider observation was made. Old native authority/heartbeat
must not be reused. Historical closeout inventories describe their then-current
record snapshots; new dated record entries do not rewrite those archived hashes.
