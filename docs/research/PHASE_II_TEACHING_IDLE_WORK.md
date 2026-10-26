# Phase II teaching policy: GPU idle-work investigation

18 October 2026 — Main-owned A-047. Local candidate ready; CUDA verification pending, not a speedup claim.

09:35UTC closeout: the later VMmonitor repair passed actualLinux and tiny
CUDA-context diagnostics; this is NOT a preparation-v3 real-image speedup or
equivalence measurement. Both56505236/56527617 areStopped with verifiedMac
custody. Newrental/fullstudy notissued. Older live-state paragraphs below retain
their historical meaning. [VM closeout](PHASE_II_TEACHING_VM_DIAGNOSIS_20261018.md).

07:29 UTC update: the still-unmodified v11 check failed during procfs exit
monitoring after 147 accepted/148 written cases. All 20 exact v1/v2 comparisons
pass, but timing/trace coverage and the full forecast are incomplete. V3 was not
deployed. The separately sealed v12 runner shares the same monitor and is held;
local 471/293/114 test counts overlap and do not clear the native failure. Main
is preserving the old failure and keeps 56505236 running. See the
[retained-check report](PHASE_II_TEACHING_RETAINED_GPU_CHECK_20261018.md) for the
causal boundary, custody state and pending material human decision.

## Finding

The model and training audits execute on CUDA, but the pipeline leaves the GPU waiting. Low utilization does not by itself show a slow or faulty RTX 4090. Both validation-only overhead and repeated full-study preparation are present.

Existing v2 native receipts on retained instance 56505236 show:

| Measured operation | Wall seconds | Preparation | Features | Feedback | Training |
| --- | ---: | ---: | ---: | ---: | ---: |
| Warmup, 20 updates | 10.0004 | 6.3378 | — | — | 3.4868 |
| Additive early, 20 updates | 21.5180 | 6.8645 | 5.1383 | 5.4881 | 3.5583 |
| Additive late, 20 updates | 23.2047 | 6.9263 | 5.2390 | 5.5710 | 3.4504 |

Other accounted buckets explain the difference from wall totals. Fixture construction is separate (about 5.1–5.3 seconds for these cases). The validation explicitly warms the image-view cache before these timing operations. Thus repeated resizing alone does not explain the warm preparation cost. Buckets mix CPU work, transfers and synchronization; they are not GPU-kernel occupancy measurements.

At 06:34:01 UTC, cgroup metadata exposed about 61.44 CPUs of quota, zero recent CPU/I/O pressure and only 0.0978 cumulative throttled seconds. Memory use was 6.41 GB against a 72.83 GB limit. This read does not support a host CPU quota, throttling or I/O-pressure explanation for the sampled idle time; it is not proof about all future load.

## Causes and bounded repairs

1. Native preparation still normalizes fresh tensors, scans/clones them in the generic adapter, transfers image/target tensors individually and later stacks recognition inputs. A candidate packed native-owned path can preserve literal pixel arithmetic and all forward batch shapes while reducing clone/transfer overhead. The generic untrusted-input isolation contract must remain.
2. The gradient safety audit materializes a CUDA boolean on the host for each parameter. Aggregating the same per-gradient finiteness predicates before one host read per device can retain refusal before optimizer/scheduler steps without per-parameter waits. Loss, gradients, optimizer, scaler, RNG and state must remain exact.
3. Each of the 176 validation cases deliberately starts a fresh worker, loads fixture evidence and writes/reads checkpoints. This contributes idle gaps but is not per-batch overhead in the full study: the study uses one worker and one teacher-cache load for all 12 trajectories. No required validation audit will be removed to improve utilization.

Deferred: generic state-fork redesign (mutation-restoration risk), normalization lookup tables (generated local tests were slower), GPU resizing/AMP/batch changes (outside scientific constraints), and small duplicate startup file hashes (not the steady-state bottleneck).

## Local repair outcome

Both bounded fixes are implemented in a distinct preparation-v3 candidate. Native preparation now packs four teaching/target banks plus a probe-recognition bank when needed, scans each packed bank once and stages each bank once. Recognition consumers use ordered contiguous slices with fallback for other orders. Adding probes preserves existing teaching objects/storage. The generic adapter keeps its clone/isolation contract. Native teacher targets are explicitly float32; review caught and corrected a cast-before-check path that could otherwise hide a complex imaginary nonfinite value.

The gradient audit retains each `isfinite(gradient).all()` predicate, aggregates compatible-device Boolean flags and materializes one aggregate per reached device group. Generated single-device tests measure two Boolean host reads total (the unchanged loss check plus the gradient aggregate), independent of 1/8/24 gradient tensors. The original code measured 9/25 reads for 8/24 gradients. No CUDA elapsed-time claim follows from those generated counts.

Main's final four-suite run passed 178 generated tests in 32.17 seconds. A separate run from the sealed candidate, with production module-path checks, passed the same 178 tests in 30.78 seconds. Counts overlap, not 356 independent tests. Both XML records have zero failures/errors/skips; 178 unique nodes cover all 119 test-function families in the declared 22 source test files. Generated tests cover exact features, losses, real/temporary updates, state/RNG, ledgers, invalid-input refusal, inference-first use, probe attachment and transfer granularity.

The [combined bounded internal review](../../outputs/reviews/2026-10-18_teaching_idle_work_internal_review.md) accepts local sealing with no open findings. This is not independent-person or native execution approval. Detailed [gradient](../../outputs/research_notes/2026-10-18_idle_gradient_implementation.md) and [preparation](../../outputs/research_notes/2026-10-18_idle_preparation_implementation.md) reports retain RED/GREEN evidence.

Candidate: `outputs/phase_ii/teaching_idle_20261018/package-preparation-v3`, 103 payloads / 2,040,935 bytes. Inventory SHA-256 `62214a3598f58df5c77edd250860d87a18d785995531282d17feada907e243fe`; archive 564,922 bytes / 104 members, SHA-256 `610fa8c5bda94f4ea28732985dd54992f292e1eae2ff0c73b97981f5e06f9d80`. Main reverified every package/archive member after sealed testing. Configuration, population, input pins, requirements and the unapproved authority template are byte-identical to v2. Old archives were not edited. Only three production files differ, plus two new test files and provenance metadata.

## Verification and provenance

At 06:32:36 UTC, the original immutable v11 validation had 72 physical completion receipts and no terminal failure. All 20 exact comparisons had already passed. It continues under its original independent research timeout, untouched. No candidate is deployed and no full study is released.

At 06:39:06 UTC it had advanced to 84 receipts / 756 CUDA training audits / 20 exact comparisons, with no terminal failure or exit. Instance 56505236 remained running. These are old v2 results, not candidate v3 CUDA proof.

Evidence sources: native `run1/timing-*/receipt.json` cost buckets read on the exact retained host; worktree `experiments/teaching_pilot/{native,images,adapter,runner}.py` and `experiments/teaching_policy/episode.py`; frozen source archives and active-check receipts remain unchanged. Exact worker identity and operational readbacks are recorded in the [execution checkpoint](../../outputs/research_notes/2026-10-17_phase_ii_teaching_pilot_execution.md).

Local tests use generated pixels/tiny models only. They cannot establish CUDA speed or real-data equality; a separately pinned candidate needs applicable GPU equality and complete-path timing gates before study use. The existing v2 evidence is not automatically proof for changed source. No teacher re-extraction or Mac real-data/model/tensor execution is authorized.

## Scope, self-review and handoff

Affected rubric criteria: implementation depth, reproducibility, fairness and measurement integrity. No new scientific result, novelty claim, task or pairing proof is asserted; Flowers remains development/history. All scientific settings, audits, cache lifecycle and cost accounting remain frozen. Main integrates one combined bounded internal review; A/B/C remain on hold. Institutional/human submission review remains required.

Files changed in this milestone: the plan, findings note and compact records; worktree `experiments/teaching_policy/episode.py`, `experiments/teaching_pilot/{adapter,native}.py`, two new generated tests, byte-only candidate sealer and the distinct inventoried candidate. Self-review: correctness/device use is separated from efficiency; scientific settings are unchanged while source bytes are explicitly versioned; observed old-code times are distinguished from unmeasured candidate speedup. Next handoff: prepare/test a distinct finite non-overlapping candidate GPU gate, preserve the current terminal check once, then verify candidate equality, memory, complete-path timing and forecast before study use. Do not substitute old v2/v4 acceptance for new source. Instance 56505236 stays running throughout.
