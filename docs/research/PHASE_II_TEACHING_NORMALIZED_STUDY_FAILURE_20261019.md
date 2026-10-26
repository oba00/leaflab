# Normalized study: telemetry-abort diagnosis and verified failure custody

19 October 2026, 16:11 Shanghai · Main Supervisor · failed partial study, not scientific completion.

## Outcome and scope

The optimized unchanged study on instance56653769 terminated during its second
trajectory. Random17 completed60epochs/5100updates; additive17 reached step4404,
epoch52,198feedback episodes. The other ten trajectories did not run. No full
recognition, interaction, selection or cost-matched conclusion is available.
Frozen R/A/I/C×17/29/43,60epochs,batch12,teacher reuse and test exclusion were not
changed. The earlier46-case parity/CUDA/resource validation and measured ordinary
warm-path benefit remain engineering evidence, not a completed study result.

## Evidence-backed immediate cause

At08:01:02UTC the telemetry subprocess querying GPU statistics with `nvidia-smi`
failed to answer within its3second timeout. The last preceding rows had accepted
GPU ownership and CUDA/no-fallback evidence. The rejected row records
`TimeoutExpired`, not an arithmetic mismatch or CPU fallback.

The sealed `telemetry.py:849–850` supplies `timeout=3`; its broad exception path
at879–884 latches the error and the sampling thread exits at890–894. The
controller polls `telemetry.check()` before each worker wait
(`remaining_run.py:187–195`), turning that single rejected sample into
`RuntimeError('telemetry admission/activity evidence failed')`. Owned cleanup
then interrupts the worker. This monitoring policy can abort a progressing
study; it is not a healthy-work elapsed deadline.

The worker saved a native-verified partial failure state and recorded
`KeyboardInterrupt`. The owned GNUtimeout parent was reaped with returncode-9;
the controller was reaped with returncode120. The supervisor's adopted cleanup
verified both registered generations absent. These exact negative statuses are
retained, without attributing the -9 sender or interpreting120 beyond its
observed value. No scientific-success terminal audit is claimed or relaxed.

The original SSH connection separately ended255 at an unknown exact time/cause.
Fresh observations proved the same supervisor/controller/worker survived that
disconnect and continued training. There is no evidence that SSH caused the
statistics-query timeout. One later read-only repetition of the exact query
returned0 in0.0321s at08:11:20UTC. This establishes response at that later moment,
not a diagnosis of hardware/driver health or an explanation of the earlier delay.

## Saved work and custody

- Random17 endpoint:18,168,359B,
  SHA256 `817054c29caf287a2538ed84f38741a4fea30f4b80b4b0f5205074555a0230b3`.
- Additive17 failure-state:18,167,655B,
  SHA256 `a6a4c7d316f97fb71e5bf3e95e18890a5003dff711dec2f0aa3eda97f2cfb989`.
  Saved bytes/native readback do not themselves establish a supported exact resume.
- Main fresh closeout08:07:56UTC verified authority/operator/helper pins,
  exact host/container/GPU identity, owned/GPU-process absence and providerRunning.
- Once-only preservation66057, copy68036 and Mac byte verifier26309 all exited0.
  All1086payloads/434,943,448B and1087closed readbacks were checked, including
  932JSON files/25,186JSONL rows. No Mac tensors were deserialized or executed.
- Archive157,379,266B,
  SHA256 `c9e51ccaa208e3da5dd521b4905b69c2f72570203173368e83a0cdbf1f3573a9`;
  inventory `9944f492e8ecd90ae79a2ed1762a65dc544938a9a759af75e24ec191dc2eb780`;
  receipt `5588986ed2feeb4bf8d950547cc76e4cd18a660f63a09b0fb482c0ab270c0d0a`.
- [Mac custody proof](../../outputs/preservation/teaching_normalized_study_56653769_20261019_remaining9/custody-proof.json)
  SHA256 `07f99bc4a2c2144bc19e1ee427ff7b4fa7b8ba8721449f9670078286b9c8728a`.
  It retains terminal_returncode120, null study summary,
  scientific_acceptance=false and study_release=false.

All unique remote ROOT/OPS files remain; no cleanup, overwrite, archive removal,
provider Stop/restart/rental or native retry was issued. Local SSH evidence and
Main observations remain in the [harness records](../../outputs/phase_ii/teaching_host_56653769_20261019/harness-repair/).
The GPU instance is Running but training is idle, so rental charges continue.

## Proposed next handoff, not implemented or released

The existing internal reviewer recommends distinguishing a bounded recoverable
sampling timeout from immediate-fatal identity/ownership/parse defects. A
prospective design would retain each rejected row, never reuse stale values,
require a fresh full accepted row within a finite active-evidence gap, and keep
real stall/resource/identity safeguards. Merely ignoring errors or increasing
an arbitrary timer is not an accepted fix. Preserve the original exception on
failure closeout rather than masking it with a second monitor-close exception.

Any recovery must separately prove which completed trajectories can be reused,
whether an exact full-state resume is supported, and the honest accounting of
any partial replay. No such consumer/recovery authority exists yet. Do not
assume a failure-state file is a resumable whole experiment, rerun random17,
or automatically start another study. Main's next handoff is a material human
decision on repaired monitoring and a reviewed recovery plan, not routine approval.

## Verification, attribution and limits

Affected rubric surfaces: implementation correctness, reproducibility, controlled
methodology, resource/cost accountability and honest critical evaluation. Main
verified actual native terminal/identity facts and all-member Mac custody.
Existing memory_bound_review checked failed byte-custody eligibility; existing
atomic_authority_review independently inspected the local failure chain. These
are internal AI reviews, not independent-person or institutional approval.
The existing reviewer also accepted this report's bounded wording (C0/I0/M0);
that is not a scientific-success or recovery-release approval.

Self-review: failures remain failures; no prior result, class table, source,
scientific setting or approval has been rewritten. Files changed are this
report, four research-record addenda, the execution/status/next/source-of-truth/
risk/contribution/weekly/registry records, and Main's metadata-only closeout,
failure-observation and download-batch files. No sealed runner/scientific source
was edited and no monitoring fix was implemented.
Human review remains required for submission and any material replay decision.
