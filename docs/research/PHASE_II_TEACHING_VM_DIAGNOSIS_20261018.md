# Teaching runner: VM lifecycle diagnosis, repair and closeout

18 October 2026 · Main-owned A-047 · engineering evidence only

## Outcome

The VM monitoring path is repaired and has passed focused Linux/process and CUDA-context diagnostics. The RTX3090 VM56527617 was stopped once after verified off-instance preservation; independent provider readback reports **Current: Exited; Intended: Stopped**. The prior RTX4090 instance56505236 is also stopped. Both disks were retained; neither was destroyed, deleted or restarted. No replacement was rented and no follow-up remains active.

This is readiness for the next controlled native validation, **not clearance to launch the twelve-run study**. Real-image equivalence for preparation-v3, the pinned scientific runtime, complete timing/trace coverage and a reliable twelve-run duration remain unmeasured on this VM. No new scientific endpoint or class result was produced.

## What was wrong

The retained container's original v11 failure was an uncaught `ProcessLookupError`/ESRCH while procfs files disappeared during shutdown. The worker had written a receipt, but that did not prove that termination and fresh GPU-disappearance checks had completed. The narrow container fix preserves strict generation checks and requires a previously bound pidfd; it does not accept arbitrary empty command lines or all OS errors.

Inspection on the full Ubuntu VM found a separate routing gap: `linux_vm` never entered that pidfd admission path. Its older direct-PID mapping therefore could not inherit the container repair merely because the same source file was present. The new VM path uses a metadata-only inherited-socket rendezvous before source copying, PyTorch, fixture construction or CUDA work. It independently validates the worker and exact GNU-timeout parent, brackets `pidfd_open` with identical identity reads, writes durable admission evidence, then releases the worker.

During shutdown, every still-observable worker/parent birth, namespace, command and NSpid must match. Only ENOENT/ESRCH means an unavailable procfs observation; EACCES, EIO, changed generations, wrong/competing GPU PIDs and missing birth receipts fail. Completion still requires the matching saved birth, terminated pidfd, two consecutive fresh empty NVIDIA process observations, a successful reaped timeout parent and the original result validator. Pre-CUDA empty GPU inventory is normal, not exit evidence.

Earlier launch preparation also exposed avoidable pytest cache files inside a sealed source tree. The diagnostic operators now disable bytecode, plugin autoload **and** `-p no:cacheprovider`; the latter is necessary because plugin-autoload suppression alone does not disable pytest's built-in cache. Historical failed launch/cache records remain intact. No native experiment began in that corrected4090 attempt.

## Verification actually performed

| Evidence | Observed outcome and limit |
| --- | --- |
| Test-first VM repair | Initial19 failures; additional targeted failures exposed missing parent/birth checks, exit races and disconnect handling before correction |
| Frozen packet2, Main local verification |301 passed,3 explicitly Linux-only skips on Mac; generated fixtures only |
| Actual VM metadata suite |303 passed,1 failed,0 skipped; the sole failure was a hard-coded Mac archive path in a test fixture, not production code |
| Portable fixture correction | Same4448-byte archived metadata, adjacent lookup; focused equivalent case passed1/0/0/0. Original failed suite remains failed and separately preserved. Aggregate coverage is304 distinct cases, not a retroactively green original run |
| Actual driver primitive | Own64MiB allocation;64 uint32 values filled and read back exactly; own context closed; no model, image, teacher or scientific RNG |
| Actual production launcher/monitor topology | Three synthetic CUDA-context workers, exact NVIDIA PIDs3352/3396/3441, direct guest mapping, GNU-timeout rc0/reaped, pidfd termination and repeated GPU absence |
| Scientific receipt boundary | Each synthetic worker explicitly reports engineering-only/native-measured false. The unchanged scientific validator rejected all three, as required |
| Cleanup/integrity | Measured owned processes and GPU compute inventory empty; no fd leak;31 source files unchanged |
| Internal review | Combined C0/I0/M0, engineering-only; not independent-person or institutional approval |

The initial full metadata invocation took7.22 seconds. The three CUDA topology fixtures together took about43.3 seconds, including finite dwell and NVIDIA/identity queries. Neither duration estimates student training time or proves sustained GPU efficiency. Low dashboard utilization during these checks is not evidence of CPU training: no student training was attempted.

## Host, source and methods

The human-rented host was Ubuntu22.04.5, kernel6.8.0-59-generic, systemd PID1, KVM/direct guest procfs, Python3.10.12 and RTX3090/24GiB, driver580.95.05. Boot was `b49be8af-6b9b-42c0-a51f-685904d5525c`, PID1 ticks121, namespace `pid:[4026531836]`, GPU `GPU-890a9ed4-8bde-24df-fa98-1d298aa96e45`, provider host63709/machine57401. Live memory admission passed with the unchanged10GiB cache/4GiB reserve policy. Only isolated pytest8.4.2 test dependencies were installed; no scientific runtime, OS or driver installation was performed.

The diagnostic source inventory is `e6aca073f300c23a59b5fe7d2a5b699b8a12248a2fc8ad2f8a9b0e795e2976f1` (31 files/225385 bytes). Packet2 is77016 bytes, SHA `0567ce20c6c00fac6a01ac87c4e9dcaf4deba1c1992ecb11972213d44721b689`. Packet1 was superseded locally before any upload and remains historical. The actual source/test hashes, test-first evidence and narrow file changes are in the [implementation report](../../outputs/phase_ii/teaching_vm_diagnosis_20261018/implementation-report.md) and [combined review](../../outputs/reviews/2026-10-18_vm_lifecycle_combined_review.md).

The CUDA primitive uses the driver's memory fill/copy operations, documented by [NVIDIA](https://docs.nvidia.com/cuda/cuda-driver-api/cuda_driver_api/group__CUDA__MEM.html). This is a small API/ownership diagnostic, not numerical model equivalence or a throughput benchmark.

All scientific settings and prior sealed scientific sources remain unchanged: R/A/I/C×17/29/43,60epochs,batch12,1020train/1020validation,34680 retained train-only teacher observations, no6149-test access, fixed losses/optimizer/scheduler/precision/RNG/geometry, twelve endpoints before random-cost continuation and200-total-epoch random cap. No teacher extraction or real image/model/tensor/feature execution occurred on the Mac or this diagnostic VM. Flowers remains development/history, not a novel independent task or pairing proof.

## Separate scientific gates

| Gate | Current status |
| --- | --- |
| Measurement: exact outputs/state/RNG and complete runtime observations | Prior v1/v2 engineering comparisons retained; no new v1/v3 real-image equality/complete176 clearance |
| Selection: policy histories, seed/episode/fit integrity | No new policy history or selection outcome from this diagnosis |
| Recognition: fixed endpoints/all102classes | Unchanged historical seed17 four-arm results; missing seeds are not filled by fixtures |
| Cost matching and twelve-run duration | No new complete-path forecast or matched-cost result; driver/context timings must not be extrapolated |

## Preservation and shutdown

The approved Mac destination is `outputs/preservation/teaching_vm_diagnosis_56527617_20261018`. Once-only remote preservation10508 produced4822 regular payloads/926105 bytes and1428 symlink metadata records; links were not followed or recreated. Public test-dependency environment duplicates were excluded. The471241-byte archive SHA is `c9a531ee098d42629455582bf2dfc909c191426c4e5c712c8ac9b0a0d817e84c`; inventory SHA is `55569fb7df0af75dc0edc3ff7bd6d315177bfdf4a67bf3d48b8e43e643faece9`.

Copy42683 and Mac verifier76050 exited0. Every destination member and the inventory were independently reread for count, size and SHA. All333 valid JSON documents,154 JSONL files and two intentionally invalid generated negative fixtures were accounted for without converting failures into successes. The typed proof separately binds the original303/1 failure and equivalent portable1-case pass. No tensors were deserialized. [Custody proof](../../outputs/preservation/teaching_vm_diagnosis_56527617_20261018/mac-byte-json-proof.json) and [provider readback](../../outputs/preservation/teaching_vm_diagnosis_56527617_20261018/provider-stopped-readback.json) are retained.

Main notified the human of exact instance, inventory, destination and verification before submitting one Stop at about09:33UTC. Independent refreshed/expanded provider readback at09:35UTC confirmed Exited/Stopped. This was well before the Main-selected09:50 diagnostic/10:05 custody bounds. Stop retained disks; it is not permanent archival storage, a guarantee of restart, or deletion of storage. No further provider action is authorized or scheduled.

## Readiness, limitations and next handoff

The monitor repair is ready for a freshly admitted Linux GPU's controlled real-work check. A more expensive GPU is not a remedy for the diagnosed monitor exception; neither this check nor dashboard utilization establishes which GPU completes the full study fastest. Before another paid run, prepare the current-source sealed validation and study operators locally, use a genuinely direct Linux VM or separately admitted container path, retain the pinned Python3.11/PyTorch/CUDA scientific environment, and keep cache/test artifacts outside source seals. Do not reuse instance-bound4090 operators or stale study acceptance pins.

The next actual GPU must first pass real-image v1/v3 equality, complete state/optimizer/RNG readbacks and stable complete-path timing/forecast gates. Only those measurements can justify a full twelve-run schedule. The current human request does not rent another host or authorize a study on a different host, and no new routine approval was requested while the human was away.

Affected rubric: implementation depth, reproducibility, experimental controls and critical evaluation. Provenance is direct source/test/runtime receipts plus AI-assisted Main integration and bounded internal review; no fabricated results, approvals or independent-person claims. Files changed: four VM lifecycle source files, two narrow source tests, isolated diagnostic/portable-fixture/custody operators and project records; old scientific packages and result tables unchanged. Self-review: source hashes, original failure retention, actual Linux/CUDA evidence, absence and custody/Stop were checked; full scientific clearance and speedup are explicitly not claimed. Next handoff: Initiator readiness/resource decision after return, no automatic rent/restart/study.
