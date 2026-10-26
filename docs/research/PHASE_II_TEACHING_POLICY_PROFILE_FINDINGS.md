# Phase II teaching-policy profile — findings

17 October 2026 · Instance 56353164 · Engineering profile, not a recognition experiment

## Outcome

The complete prepared profile ran successfully on one RTX 4090 with a 50 GB disk allocation. It exercised real training-image preparation, frozen-teacher extraction, two separate full-backbone Compact learners, actual-AdamW temporary updates, probe scoring, controller fitting, state restoration and checkpoint readback. The scientific source was not changed during execution and there was no native retry.

The native timed region took **18.6723 seconds**. Peak student CUDA memory was **2.663 GiB allocated / 3.143 GiB reserved**. This answers the immediate hardware question: **the supplied 4090 and 50 GB allocation were sufficient for this exact finite profile**. It does not establish a hardware minimum, a 200-epoch completion time or full-study readiness.

There is **no measured recognition improvement** from this milestone. Both policies chose the same online sets. In the tiny grouped offline check, the interaction predictor was worse than the additive predictor. Observed interaction contrasts were below one millionth of a probe-NLL unit; their scientific materiality is not established.

All unique outputs were copied to the Mac and verified before Stop. The provider independently showed **Current Status: Exited; Intended Status: Stopped** for instance 56353164 at the closeout readback recorded at 06:22:43 UTC. It was not deleted or restarted. No GPU is being kept on for report writing.

## What actually ran

The sealed profile used 24 official Flowers training photographs: 12 teaching and 12 probe images, with one fixed anchor. No validation or test images were accessed by this profile. Flowers already serves as development/history for Phase II; this is not a claim that its test split has never been evaluated by the project.

There were two fresh, separately instantiated student/optimizer trajectories, both initialized with seed 17. Each received three real warm-up updates, followed by two feedback-and-commit episodes. Each episode tested nine sets of four teaching views twice from the same learner snapshot. Both controllers scored the same menu before that episode's utilities were revealed. Each online fit used only that trajectory's earlier observations.

The frozen DINOv2 teacher was observed once and then unloaded before student profiling. Selected crops add a training loss; Compact's ten-view recognition path remains unchanged. The [methods report](PHASE_II_TEACHING_POLICY_PROFILE_METHODS.md) gives the complete recipe, mathematical controls and provenance.

### Measured work

These are actual counters, reconciled against the finite contract—not projected workload.

| Operation | Shared teacher stage | Additive trajectory | Interaction trajectory | Separate offline check |
| --- | ---: | ---: | ---: | ---: |
| Teacher-view observations | 204 | 0 | 0 | 0 |
| Teacher forward calls | 60 | 0 | 0 | 0 |
| Temporary updates completed | 0 | 36 | 36 | 0 |
| Probe evaluations completed | 0 | 36 | 36 | 0 |
| Probe photograph observations | 0 | 432 | 432 | 0 |
| Real updates completed | 0 | 5 | 5 | 0 |
| Student candidate-view observations | 0 | 2,000 | 2,000 | 0 |
| Recognition-view observations | 0 | 9,240 | 9,240 | 0 |
| Policy set scores | 0 | 36 | 36 | 36 |
| Pair evaluations | 0 | 270 | 270 | 216 |
| Regression rows processed | 0 | 54 | 54 | 36 |
| Controller fits | 0 | 4 | 4 | 2 |
| Menu combinations enumerated | 0 | 3,640 | 3,640 | 0 |
| Failures | 0 | 0 | 0 | 0 |

Each trajectory's candidate count includes 32 feature-extraction views. Both predictors were scored and fitted within each trajectory for diagnostics, explaining why even the additive trajectory includes pair evaluations. This is not a clean production-cost comparison between one additive controller and one interaction controller. The offline check used retained records and performed no additional student or teacher inference.

All four live-state and random-state restoration checks passed. Both initial model-state digests matched. Both final model/optimizer checkpoints passed native tensor readback; their saved bytes matched those receipts after transfer. The teacher-state digest was unchanged. Native and supervisor exits were clean, and owned process groups were absent before preservation.

## Timing, memory and storage

| Timed component | Seconds |
| --- | ---: |
| Complete native timed region | 18.6723 |
| Teacher/input-preparation stage | 5.0848 |
| Trajectory orchestration, including offline diagnostics | 13.2294 |
| Additive trajectory | 6.5562 |
| Interaction trajectory | 6.5036 |
| Additive model construction/warm-up region | 0.4053 |
| Interaction model construction/warm-up region | 0.3334 |

The teacher-stage timer includes input verification and image preparation; it is not pure encoder latency. Trajectory timers include their warm-up and episodes. The complete timer includes additional output work; these rows must not be summed as disjoint costs. Runtime installation, asset upload, imports/admission before the timer, backup and provider closeout are outside the 18.6723-second region. Native process start-to-exit was approximately 21.62 seconds. Setup took approximately 220.33 seconds while input upload overlapped it.

| Memory observation | Allocated bytes | Reserved bytes |
| --- | ---: | ---: |
| Teacher CUDA peak | 532,987,904 | 637,534,208 |
| Additive student CUDA peak | 2,859,225,088 | 3,374,317,568 |
| Interaction student CUDA peak | 2,859,225,088 | 3,374,317,568 |

Whole-worker peak resident memory was 2,268,200 KiB, approximately 2.163 GiB. CUDA values describe PyTorch's allocator, not total GPU memory used by every process. The teacher and student stages were sequential; temporary branching includes live, saved and branch student states, not one model alone.

The remote working tree measured 7,163,268,251 logical bytes after completion. That includes its staged inputs, runtime and outputs, but is not an inventory of every container/global cache. The provider later reported 6.9/50.0 GB disk use. Host filesystem capacity and host RAM totals are shared-host observations, not allocation guarantees. Fifty GB was sufficient here; larger datasets, feature caches, more checkpoints or long training require a separate storage budget.

This was one short run, not a repeated hardware benchmark. Small trajectory-time differences do not establish that the interaction policy is faster. No full-program runtime is extrapolated from these two early episodes.

## All online outcomes

Utility is **reference-set probe NLL minus candidate-set probe NLL**, after the corresponding temporary update. Positive values mean a lower probe loss than the reference; they are not accuracy points. The fixed-size contrast is the signed sum of four measured utilities, not a learned pair score.

| Episode | Earlier episodes available | Complete seconds | Controller-fit seconds | Contrast, repeat 1 = repeat 2 | Committed utility |
| --- | ---: | ---: | ---: | ---: | ---: |
| additive-e0 | 0 | 3.045225 | 0.000752 | -4.76837158203125e-7 | -8.20159912109375e-5 |
| additive-e1 | 1 | 3.102954 | 0.001012 | -9.5367431640625e-7 | 2.9087066650390625e-5 |
| interaction-e0 | 0 | 3.065191 | 0.000675 | -4.76837158203125e-7 | -8.20159912109375e-5 |
| interaction-e1 | 1 | 3.102043 | 0.000894 | -9.5367431640625e-7 | 2.9087066650390625e-5 |

Both predictors chose `{v00,v02,v04,v09}` at episode 0 and `{v04,v09,v11,v15}` at episode 1, on both trajectories. Episode 0 is a shared zero-score cold start with the declared deterministic tie rule, not evidence of learned policy agreement. Episode 1 has only one prior episode of feedback.

The first snapshot's nine-set utilities ranged from -0.0001468658447265625 to 0; the second snapshot's ranged from -0.0000553131103515625 to +0.000029087066650390625. All alternatives, not just the chosen ones, are retained in the four episode JSON files. The first committed choice was worse than the reference on this probe measure; the second was better. Neither is an independent recognition result.

Both repeats were identical, giving zero contrast repeat spread. This is a deterministic common-random reproducibility observation, **not a sampling-noise estimate or evidence of a material interaction**. Float32 numerical effects, optimizer behavior and other coupled computation remain possible explanations for such small nonzero contrasts. No virtual learning rate was amplified to make them larger.

## Grouped offline diagnostic, including the unfavorable result

The four named episodes contained only **two distinct snapshot-content groups**. Identical snapshots from differently named learners stayed together. One complete group was used for fitting and one for assessment; the two assessment episode rows therefore are not two independent replications.

| Predictor | Utility MSE | Mean selected utility | Mean regret |
| --- | ---: | ---: | ---: |
| Additive | 1.7192887628392762e-10 | 0 | 0 |
| Interaction | 7.3459310829641495e-9 | -2.288818359375e-5 | 2.288818359375e-5 |

Regret is the best measured utility in the episode menu minus the utility selected by the predictor. Lower is better. This tiny check favored the additive model on both regression error and selection. It demonstrates that the pipeline can report an unfavorable interaction result; it does not establish general superiority of the additive model or reject every interaction-aware method. The grouped split is not chronological prospective validation and all probe data remain training feedback.

## Problems, limits and next boundary

No native training, state-restoration, checkpoint-readback or transfer failure occurred. The pinned DINO path reported expected xFormers-disabled/unavailable warnings; it still completed correctly.

During closeout, a read-only provider request from the Mac returned HTTP 401 before any Stop request was sent. A fresh exact-instance request from inside the instance succeeded, followed by one successful Stop. An independent authenticated provider-console readback confirmed Exited/Stopped. The access-context difference is recorded; its underlying authorization mechanism was not diagnosed or guessed. No credential was printed or saved, and no uncertain Stop was blindly repeated.

The substantive limits are more important:

- Only one anchor, 24 training images, one initialization and two feedback episodes per learner were exercised. There is no learning curve, recognition accuracy, held-out task result or statistical claim.
- The probe photographs were in the teacher-head training population. Their utility is training feedback, not independent generalization.
- Successful native branches were restored and audited. Native failure injection was not part of this run; failure rollback remains supported by the previously retained generated tests, not a newly observed CUDA failure.
- Equal-width regressors do not implement a fully general learned set policy. The interaction design replaces the additive model's per-view quadratic block with pair products; it is not a nested “same additive model plus extra pairs” comparison.
- The 200-epoch augmentation/schedule, feedback cadence, stronger ordinary/view-matched controls and matched-total-cost study remain unfrozen or unimplemented. No such study was launched.

The next useful milestone is a **source/protocol specification for the actual training study**, informed by these complete-path costs. It must define materiality/noise criteria, genuinely comparable additive/interaction function classes and budgets, competent ordinary/view-matched controls, and a total-cost comparison that permits useful additional ordinary training. This is a planning boundary, not automatic permission for another rental, dataset acquisition or long run.

The three research gates remain separate: meaningful non-additive outcomes; better selected lessons than an additive control; better recognition at declared cost. **This profile passes the engineering gate only.**

## Evidence, preservation and review

Primary evidence: [native summary](../../outputs/preservation/teaching_profile_56353164_20261017/retained/run1/summary.json), [JSON audit](../../outputs/preservation/teaching_profile_56353164_20261017/json-audit.json), [byte-custody receipt](../../outputs/preservation/teaching_profile_56353164_20261017/byte-custody.json), [independent Stop readback](../../outputs/preservation/teaching_profile_56353164_20261017/provider-stop-readback.json). Full native archive: 113 payloads / 28,729,793 bytes; 114 archive members including inventory; compressed size 25,890,700 bytes. SHA256: `80683c62b8df19506b8dd968a1b04a049e05b45226a52fecd758687be35da581`.

Destination: `outputs/preservation/teaching_profile_56353164_20261017` in the project. Every destination payload size/hash and count was checked. Mac work was JSON, source and byte storage only; checkpoints were not executed locally. A separate inventoried closeout supplement preserves these reports, Stop evidence and compact records without changing the sealed native archive.

Affected rubric areas: implementation depth, controlled methodology, reproducibility, critical discussion and honest limitations. Attribution remains with the Initiator's contrast/additive-equivalence correction and the Compact, DINOv2 and distillation sources credited in the [Phase II review](PHASE_II_TEACHING_POLICY_REVIEW.md). This is no novelty, authorship, grade or institutional-approval claim.

Files changed: exact-host operators and receipts, this report, the companion methods report, execution checkpoint and compact source/status/decision/next/contribution/weekly/registry/rubric records. Sealed scientific code, Phase I reports and tomato demo were not changed. Main performed the evidence and claim self-review; no independent-person acceptance is claimed, and A/B/C remain on hold. Next handoff: human review of these findings before choosing the subsequent study scope.
