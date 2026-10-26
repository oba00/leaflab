# Teaching validation — host admission closeout, 18 October 2026

## Outcome

The approved check on instance **56499504** did not reach scientific execution.
The sealed runner requires a unified cgroup v2 memory hierarchy, but this host
exposes cgroup v1 memory controls in a hybrid layout. Calling the unchanged
runner's memory-admission function reproduced `ValueError: unified cgroup v2 required`.
This is an operational compatibility limitation, not evidence of an RTX 4090,
CUDA, numerical-equivalence or training-performance failure.

Two real Linux process-lifecycle tests passed, with zero skips, using system
Python 3.12.3. They establish limited pidfd/parent-timeout behavior on this host;
they do **not** validate the pinned Python runtime or CUDA training.

Setup and transfer were cancelled after exact process-birth verification.
All unique pre-shutdown outputs were copied and byte-verified on the Mac.
One Stop request succeeded at **05:25:41.798 UTC / 13:25:41.798 Shanghai**.
The independent provider console subsequently showed **Exited / Stopped / Inactive**,
recorded at 05:26:39 UTC. No Delete, restart, new rental or automatic retry occurred.
The user's later suggestion to retain the instance arrived after the Stop had
already succeeded; Main disclosed that ordering immediately.

## Scope and method

Main owned this A-047 follow-on; A/B/C stayed on hold. Fresh human go-ahead covered
pinned setup and one bounded validation, not the full study. Main selected finite
operational deadlines; these were not invented quotations of human limits.
The original provider start remained 04:51:04.393351 UTC.

Target identity: `root@64.64.224.51:30114`, hostname `42026f64fc4b`, provider host
392559 / machine 103782, RTX 4090 UUID
`GPU-dc1dadf0-abc2-88d1-e6f1-f88dbbfa5db2`, boot
`ded76736-e5bf-4c42-92d7-32a3594f4bbf`. Ubuntu 24.04.5 was running in an
unprivileged container. The first-use SSH key was accepted and stored, not
independently provider-attested.

The default environments were not the pinned Python 3.11.16 runtime. A checksum-
verified official CPython source build began, under GNU timeout, but was cancelled
before installation. CUDA packages were not installed and the native runner was
not released. A partial public-input transfer was cancelled; no images or retained
model/tensor artifacts were decoded or executed on the Mac or by this attempt.

The sealed v10 memory-admission function was invoked using the observed Linux
metadata. `/proc/self/cgroup` included a v1 memory-controller row and a hybrid
row; unified `cgroup.controllers`, `memory.max` and `memory.current` were absent.
The runner's explicit v2-only check rejected that layout. It was not bypassed.

Only these existing metadata tests ran on the host:

- `test_real_linux_pidfd_survives_child_reap_without_pid_guess`
- `test_real_linux_timeout_grandchild_bound_while_waiting`

Both passed in the recorded 0.11-second pytest execution on `/usr/bin/python3`
3.12.3. The prior local v10 test evidence remains separately dated; counts are
not added together as independent experiments.

## Evidence gates and scientific boundaries

| Gate | This attempt |
| --- | --- |
| Host memory admission | Rejected: unsupported v1/hybrid layout |
| Linux lifecycle metadata | 2 passed, 0 skipped; system Python only |
| Pinned runtime and complete CUDA check | Not reached; 0/176 native cases |
| New exact-result comparisons / CUDA-use audits | None; prior-host evidence is historical |
| Speedup and complete twelve-run forecast | Not measured |
| Measurement / selection / recognition / cost conclusions | No new scientific evidence or conclusion |
| Student endpoints, class predictions, test access | None; all prior class-level findings unchanged |
| Custody and shutdown | Verified pre-shutdown payloads; independently Stopped |

Scientific v1/v2 packages, seeds 17/29/43, R/A/I/C methods, 60 epochs, batch 12,
1,020 train / 1,020 validation images, test exclusion, endpoint ordering and the
random-continuation cap stayed unchanged. No teacher extraction was repeated.
Flowers remains development/history, not novelty, a new task or pairing proof.
The existing [corrected-check findings](PHASE_II_TEACHING_GPU_CHECK_FINDINGS.md)
and [monitor readiness](PHASE_II_TEACHING_MONITOR_LIFECYCLE_READINESS.md) retain
their original evidence boundaries.

## Preservation and exceptions

Approved storage-only destination:
`outputs/preservation/teaching_gpu_check_56499504_20261018_lifecycle1`.
The archive holds **22 unique payload files / 131,985 bytes**, plus its inventory:
23 members, 24,818 compressed bytes. Every destination member, size and SHA-256
matched; 15 JSON files parsed and their terminal/test/authority outcomes were checked.
Public inputs, environment builds and already-preserved source-package duplicates
were excluded; their pins and the unique operators/logs/authority/test fixtures remain.

Archive SHA-256: `45040aa06a0a6bbf7a3f69785e607e3b566dd579811b1fc1672a563c5f84358a`.
Inventory SHA-256: `d895dc6559e245024cf69af2cae1a45bb1526bfcb6327480b822ca07d82e2ded`.

The first custody builder rejected a pytest convenience symlink before producing
an inventory or archive. A premature copy therefore failed with missing files.
The original preservation entry was not repeated. A separate metadata-only
completion recorded that failure and alias, retained its real target files, and
verified the completed archive. No external symlink was followed.

The post-Stop attempt to copy the newly created remote Stop receipt/issuance files
failed because SSH closed. The exact successful API response is preserved from
tool stdout, clearly labeled as a transcription; the provider-state readback is
separate. Those two remote post-Stop files are **not** claimed as byte-copied.
All 22 inventoried pre-Stop payloads were safely copied before shutdown.
Stopped provider storage is not guaranteed permanent custody; it was not deleted.

Primary local evidence:

- [Admission diagnostic](../../outputs/preservation/teaching_gpu_check_56499504_20261018_lifecycle1/payload/host-admission-diagnostic.json)
- [Linux test result](../../outputs/preservation/teaching_gpu_check_56499504_20261018_lifecycle1/payload/metadata-linux-tests.json)
- [Terminal outcome](../../outputs/preservation/teaching_gpu_check_56499504_20261018_lifecycle1/payload/terminal-outcome.json)
- [Mac custody verification](../../outputs/preservation/teaching_gpu_check_56499504_20261018_lifecycle1/mac-custody-verification.json)
- [Stop API readback](../../outputs/preservation/teaching_gpu_check_56499504_20261018_lifecycle1/stop-api-readback.json)
- [Independent stopped readback](../../outputs/preservation/teaching_gpu_check_56499504_20261018_lifecycle1/provider-stopped-readback.json)

## Self-review, limitations and next handoff

Main should have checked the cgroup layout **before** starting the runtime build
and transfer. That ordering gap caused avoidable setup work. Future preflight
should establish host-memory compatibility and lifecycle capabilities first.

Supporting cgroup v1 is a focused compatibility change, but not a safe one-line
removal of the v2 guard. It needs correct mount/controller mapping, effective
memory-limit and usage accounting, nested/hidden-limit handling, unlimited-limit
sentinels, and fail-closed tests. The frozen cache budget must not silently switch
to whole-host free RAM. There is no verified repair duration or native clearance yet.

Next handoff: human review of this blocked check; scope any local compatibility
repair and tests before another GPU validation. No automatic restart/rental/native
retry is authorized. The sealed v10 package is immutable and remains unchanged.

Rubric impact: implementation depth, reproducibility, methodology and critical
evaluation through transparent failure handling; no recognition improvement,
originality, grade or institutional acceptance. This is Main self-review, not
independent-person approval. Human review and any institution-required AI disclosure
remain necessary.

Files changed in this milestone: the new session's authority/setup/control/diagnostic/
custody operators and receipts; this report; execution checkpoint; compact status,
next-actions, decision, assignment, contribution, weekly and registry records.
Existing scientific source, old archives and unrelated working-tree edits were preserved.
