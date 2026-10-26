# Teaching runner memory detection — local readiness

18 October 2026 · Main · A-047

The requested memory repair is implemented, tested and packaged for a bounded
GPU validation. **316 affected tests pass; 203 checks pass against the packaged
code.** Each suite explicitly skips two Linux-only tests on this Mac. Counts
overlap. Scientific settings and the complete 176-case validation manifest are
unchanged. No GPU was contacted, restarted or rented during this repair.

## Repair

The previous runner accepted only a unified cgroup v2 hierarchy. The
[preserved host diagnostic](../../outputs/preservation/teaching_gpu_check_56499504_20261018_lifecycle1/payload/host-admission-diagnostic.json)
instead shows the memory controller in cgroup v1, with a hybrid `0::` entry and
a container subtree mounted at `/sys/fs/cgroup/memory`.

The new reader selects the actual memory controller and maps the process path
relative to the mount root. It reads v1 hard limits and current usage, applies
visible ancestor constraints, and handles the numeric unlimited sentinel without
assuming unlimited host RAM. Memory-plus-swap constraints are included when
exposed; missing enabled counters are rejected. Existing v2 behavior is retained,
with an additional mount-change check during sampling.

For subtree mounts, the reader requires the kernel's hierarchical cap. It uses
occupied host RAM, plus occupied swap for memory-plus-swap limits, as a conservative
snapshot estimate of hidden parent usage. This avoids assuming that hidden
siblings use no memory. The estimate may reject a busy shared host; it is not
a reservation or a mathematical bound on kernel charges. The original **10 GiB
cache cap and 4 GiB reserve** remain intact. Missing, malformed, duplicate,
indirect or changing evidence blocks admission.

Interface and accounting details were checked against the
[Linux memory-controller documentation](https://www.kernel.org/doc/html/latest/admin-guide/cgroup-v1/memory.html),
[Linux 5.15 hierarchy-cap implementation](https://github.com/torvalds/linux/blob/v5.15/mm/memcontrol.c#L3747),
and [mountinfo root semantics](https://man7.org/linux/man-pages/man5/proc_pid_mountinfo.5.html).
The hidden-parent estimate is an engineering inference; the kernel's usage and
precharge counters are not exact instantaneous allocation budgets.

## Local verification and review

The old code first failed the new v1/hybrid and subtree regressions. Tests now
cover the archived membership/mount topology using generated memory counters,
parent/sibling pressure, hidden hierarchy caps, unlimited values, low memory,
swap constraints, missing/malformed/duplicate counters, unsafe paths, and changes
to membership, mounts and limits during sampling. The actual stopped host's
current counters are not known from these fixtures.

The first complete affected run passed 312 tests before the last review changes.
The final run passed **316 tests, two Linux-only skips**, in 35.80 seconds.
A pre-existing generated scheduler warning remains. The packaged-code run passed
**203 tests, two skips**, in 3.84 seconds, with imports explicitly checked to come
from the new bundle. An initial packaged-test invocation had fixture import-path
errors; its corrected final invocation passed. These are local generated and
metadata checks, including harmless subprocesses and existing tiny learners.
No real images, pretrained models or retained tensors/checkpoints ran on Mac.

Main's bounded internal technical review found one missing-both-swap-counters
case. Two failing regressions were added before the fix. Follow-up review found
no remaining material issue in that scope. This is internal review, not
independent-person or institutional approval.

## Packaged handoff

- [Runner v11 verification](../../outputs/phase_ii/teaching_gpu_check_20261017/package-runner-v11-memory/source-verification.json):
  35 payloads, inventory `54223f2b43175e04190ce061795dd566a6902fca46036a462ddbb1053d26aaf4`.
- [Runner archive](../../outputs/phase_ii/teaching_gpu_check_20261017/package-runner-v11-memory/runner-source.tar.gz):
  36 members, 257,541 bytes; every member read back and verified.
- [Study v3 inventory](../../outputs/phase_ii/teaching_gpu_check_20261017/package-study-v3-memory/bundle/INVENTORY.json):
  51 payloads; inventory `979ac63be025fc196d10e00a6f51482547f687e65bc42415fafa955c3abe338a`.
  Only its operational dependency pin changes; it embeds the repaired reader.
- [Combined byte/test verification](../../outputs/phase_ii/teaching_gpu_check_20261017/memory-v11-verification.json),
  [affected test results](../../outputs/phase_ii/teaching_gpu_check_20261017/memory-v11-final-tests.xml),
  [packaged test results](../../outputs/phase_ii/teaching_gpu_check_20261017/memory-v11-sealed-final-tests.xml).

All 98 scientific v1 and 100 preparation v2 payloads still match their original
pins. The 176-case manifest remains
`5cd06f2217b833cdba413e58d04b5401c216d3382d5b579a6cf82bb0ac109572`.
The former v10 package and all preserved failures remain immutable. No loss,
optimizer, RNG, precision, image preparation, cache policy, seed, split, epoch,
batch, metric or scientific workload setting changed.

## First action on the next GPU check

After unpacking the source-only runner, run this small check with the available
system Python **before** installing/building a runtime or transferring inputs:

```sh
python3 -I -B teaching_gpu_check/preflight.py
```

It imports only standard-library code and prints memory JSON: `ready` with exit0,
or `blocked` with exit2 and the reason. This is memory admission only. Repeat it
under the pinned runtime, then run the two Linux lifecycle tests and the existing
bounded CUDA/exactness/timing validation. A valid host, full CUDA check and measured
forecast remain prerequisites for the study. A GPU-model change is not indicated
by this memory-parser defect. Instance 56499504's last independently verified
state remains Stopped; this local repair performed no provider action.

## Scope, provenance and next handoff

Source changes in the existing isolated preparation worktree:
`tools/teaching_gpu_check/{environment.py,memory_v1.py,preflight.py,README.md}`,
its environment/new-memory tests, and the study packager/test dependency pin.
New source packages and this readiness record are local artifacts; no commit,
merge or public upload was performed. Compact assignment/status/next/decision/
contribution/weekly/registry records retain the prior history.

The Initiator explicitly requested implementation and local testing. Main owned
the repair and integration; A/B/C remained on hold. The debugging and test-first
workflows produced the reproducer and regressions; final verification checked
the actual packaged bytes. Affected rubric: implementation depth, reproducibility
and critical evaluation. No speedup, recognition gain, twelve-run duration,
novelty, grade or submission approval is claimed. Human review and institutional
disclosure requirements remain applicable. The handoff is ready for GPU validation.

## 18 October 14:05 Shanghai — current-instance study handoff

The later user-supplied instance 56505236 passed live memory admission, the
pinned runtime and both real Linux lifecycle tests. Its single native check is
running; this is not yet full-study clearance. The Initiator explicitly approves
all twelve unchanged runs on this same GPU after all checks pass, with no routine
question or shutdown between stages. Older automatic-Stop instructions do not
apply to this retained instance.

During handoff preparation, Main reproduced a stale hard-coded prior instance
in the study evidence loader. Study v4 now requires the current authority's
instance, hostname, boot and GPU to match the preserved check, and enforces the
v11 source pin. It also requires inventoried supervisor/outer birth and matching
successful parent-reap evidence. The worker repeats the same admission. This is
an operational evidence repair, not a scientific or running-check modification.

The regression first rejected valid new-instance custody. The final affected
suite passed 335 tests with two Mac/Linux-only skips and the pre-existing tiny
generated scheduler warning; 83 study tests then passed against the sealed
package with import paths checked. Early packaged-harness layout/import errors
were corrected; they were not GPU failures. Bounded internal review found no
additional material blocker in this change. No real image, pretrained model or
retained tensor ran on Mac.

[Study v4 package evidence](../../outputs/phase_ii/teaching_gpu_check_20261017/study-v4-package.json)
records all 51 payloads/985,545 bytes and every archive member. Only study
`evidence.py`, `run.py` and its generated evidence tests differ from v3. All
scientific v1/v2 payloads, the v11 check/monitor and 176-case manifest remain
byte-identical. [Affected tests](../../outputs/phase_ii/teaching_gpu_check_20261017/study-v4-local-tests.xml)
and [sealed study tests](../../outputs/phase_ii/teaching_gpu_check_20261017/study-v4-sealed-study-tests.xml)
support the local claim, not native success or a measured speedup.

Main remains accountable under A-047; A/B/C are on hold. The affected rubric
surfaces are implementation depth, reproducibility and critical evaluation.
Next handoff: tested session-only custody/reaping operator, complete native
acceptance, off-instance check custody, then a finite measured study schedule.
Do not repeat extraction, validation issuance or change scientific settings.

At 14:12 Shanghai the session-only study/custody handoff also passes ten focused
tests under the local isolated Python 3.11 runtime. Main's combined internal
review corrected comparison ordering and ensured completed but non-clearing
checks can still be preserved without granting study acceptance. The custody
proof is distinct from the sealed v4 metadata acceptance gate. The exact source
pins and future command/deadline sequence are in the execution checkpoint.
An abrupt OOM/SIGKILL with missing final lifecycle JSON still needs a separately
reviewed non-native custody recovery; it is not permission to rerun science or
stop this retained GPU. No new helper, study source or authority was deployed.
