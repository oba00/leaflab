# Phase II image adapter and bounded profiling package

17 October 2026 · Main-only preparation · No native execution

## Outcome

The real-image/teacher adapter and finite native profiling entry are implemented. **61 generated checks pass**: the existing 35 core checks plus 26 image-adapter, teacher, trajectory and launch checks. This establishes source behavior under generated fixtures—not actual CUDA compatibility, measured hardware requirements, useful teaching interactions or readiness for the full 200-epoch study.

No real photograph was decoded, no pretrained tensor/model was loaded on the Mac, no GPU/provider/SSH operation occurred, and no acquisition or installation was performed. Byte hashing of retained inputs and JSON cohort construction were the only real-data operations. Phase I result reports, the original Phase II review, core-v1 archive and tomato demo were preserved.

## What was built and how

A new isolated `experiments/teaching_profile` namespace connects existing components without modifying their scientific code:

| File | Responsibility |
| --- | --- |
| `views.py` | Sixteen fixed original-image crop rectangles and corresponding 224/448 tensors |
| `adapter.py` | Counted ordinary-plus-selected-view loss, ten-view probe recognition and fixed learner-conditioned features |
| `teacher.py` | Frozen teacher calls, bounded four-view chunks, 768-dimensional features and float64 retained head |
| `runner.py` | Separate student/optimizer trajectories, delayed feedback, observed contrasts, grouped offline checks and timing |
| `contracts.py` | Train-only cohort, exact metadata/path checks and finite exact-host authority |
| `native.py` | Sealed source/runtime/input admission, real loaders, profile outputs, state readback and failure records |
| `launch.py` | One exclusive-create release under independent GNU timeout; no retry/provider action |

Code remains in the existing isolated leaf-reference-preparation worktree and is included in the source archive. The [implementation plan](../superpowers/plans/2026-10-17-teaching-policy-image-profile.md) fixes the finite profile choices. The original [source specification](PHASE_II_TEACHING_POLICY_SPEC.md), [core verification](PHASE_II_TEACHING_POLICY_CORE_READINESS.md) and [proposal/prior-work review](PHASE_II_TEACHING_POLICY_REVIEW.md) remain authoritative for their respective scopes.

### Image and loss contract

The candidate menu uses sixteen half-width/half-height windows with top-left x/y in {0,1/6,1/3,1/2}. Bounds use floor left/top and ceil right/bottom after EXIF orientation. Each chosen rectangle is resized bilinearly to student224 and teacher448. Compact's original whole-image overview plus nine detail tiles, attention, branch heads and equal probability fusion are unchanged at recognition time.

The profile's training objective is:

`ordinary T4, alpha .25 final-mixture distillation + .25 × mean selected-view T4 KL`.

Exactly four candidate views per teaching image contribute to the added term. Their logits reuse the existing detail projection and classifier; no new head, relative loss, coverage correction or gate is added. The teacher is the generic frozen DINOv2-B/14 encoder with the retained training-fitted Flowers head, not a refitted teacher. Its separate global target uses the existing 448 short-edge bicubic resize/center crop.

The profile trains all encoder parameters with the existing constructor's frozen BatchNorm statistics. AdamW uses head LR .001, encoder LR .0001 and weight decay .0001, float32, constant LR and no scaler. These are explicit **short-profile engineering settings**, not a frozen claim that this is the final competent 200-epoch recipe. The actual student optimizer moments are copied into temporary branches; no virtual-rate amplification or SGD substitute is used.

### Features and feedback

Each candidate receives eight pre-outcome values: crop x/y; teacher entropy; current-student entropy; teacher top-two probability margin; student's probability of the teacher's top class; KL(teacher||student); and class agreement. Entropies are divided by log102; the prediction-derived features use temperature1. Both policies receive the same fixed values. Neither sees the current probe outcome, labels as features, selected-set attention or a different candidate-information budget.

Each online controller fits only its own trajectory's committed historical episodes. Both predictors also score the common menu for diagnostics; that extra work is counted. Separate offline assessment groups identical model/optimizer/flag/buffer/gradient snapshots across policy names together. Thus naming two identical initial students differently cannot create a false assessment split. Offline labels never become the observed utility for another online student.

## The bounded profile—not the full study

The prepared cohort is deterministic and fixed before pixels are opened. It contains **24 official training images: 12 teaching and 12 probe, zero validation/test**. All endpoints from the retained exact/near-duplicate candidate metadata are excluded before SHA256-based selection. No photographs were visually screened to improve outcomes.

Teaching IDs: 6480, 4970, 4238, 401, 7059, 5718, 1602, 3555, 5755, 3719, 6550, 6845. Probe IDs: 4059, 2927, 2901, 3440, 6989, 7113, 6335, 4851, 3101, 5431, 5670, 7803. Anchor: 6480. This is not a balanced benchmark or a replacement official split. Image identities are disjoint and known duplicate candidates excluded; physical-subject independence remains unknown. Probe photographs previously participated in teacher-head fitting, so their loss is training feedback, not independent generalization.

Each fresh student receives three warm-up steps and two feedback/commit episodes. Every episode measures nine four-view sets twice from the same snapshot. Two separate trajectories therefore require 72 temporary updates/probes and ten real updates. Each begins from matched initialization, then commits its own pre-scored choices. This is enough to exercise the path, not to compare learned policy quality.

The teacher stage requires 204 views (17 per teaching image: global plus16 candidates), in60 forward calls at the fixed maximum chunk of4. Native expected student accounting per trajectory is2,000 candidate-view observations including32 feature views,9,240 recognition views,36 temporary updates/probes and5 real updates. Actual counters, not just these arithmetic expectations, must be reconciled after native execution.

The [input inventory](../../outputs/phase_ii/teaching_profile_20261017/input-pins.json) identifies42 existing files /358,527,869 bytes. These include24 image payloads, retained initializer/head and the pinned DINO source/weights/admission files. Every required byte identity was checked locally; none was decoded or loaded as a model. The source kit does not duplicate those large assets or include validation/test images.

## Verification and problems found

Final focused regression: **61 passed in4.84 seconds** under the existing local environment. This is generated suite duration, not GPU throughput. [Test receipt](../../outputs/phase_ii/teaching_profile_20261017/tests.xml).

Tests cover corresponding geometry on generated pixels, an independent loss calculation, detached/copied teacher targets, gradient flow, exact ten-view probe NLL, immutable feature inputs, state/RNG preservation, malformed/split/group/path rejection, source tamper and authority/deadline refusal, teacher chunk accounting including failed calls, separate student/optimizer objects, delayed own-history fitting, identical-snapshot grouping and no retry after a failed step. The original35 tests retain additive-equivalence, observed-interaction, optimizer-state and failure-rollback checks.

Development caught and repaired event-counter integration and cohort lookup errors, plus generated-fixture mismatches with the archived model/loss dictionary keys. A final control review caught a more substantive issue: the first offline split treated identical snapshots from differently named students as distinct groups. It now groups by complete registered snapshot content without learner identity. The earlier generated output/test receipt is retained with `pre-split-fix` in its name and is explicitly superseded; no real-data result was involved.

The [current generated demonstration](../../outputs/phase_ii/teaching_profile_20261017/generated-results.json) has four episodes and72 temporary steps/probes. Each two-example trajectory records360 candidate observations,1,540 recognition views and5 real updates. All four live-state/RNG restoration checks pass. The generated offline interaction predictor happens to select better in this tiny corrected fixture; this is not a recognition finding, useful-interaction claim or reason to select the method. All outcomes are retained, not only favorable summaries.

Both common-random repeats produce identical contrasts here: about1.90735e−6 for the first snapshot and4.76837e−7 for the second. These small float32 quantities are not evidence of material interaction. Zero repeat spread in a deterministic fixture is not an estimate of sampling variation. The offline record has only two distinct snapshots, with both policy copies of each grouped together; it is an isolation check, not a generalization study.

## Native release safeguards and remaining work

The source refuses Mac execution before asset access, inactive/stale/wrong-host authority, altered source, existing output paths and unsupported runtime. The sole launcher binds inventory/cohort hashes and exact host identity, then uses an independent absolute-remaining-time GNU timeout. A one-hour original-start ceiling with at least five minutes after research is a conservative package guard—not a claim that the human has approved a numeric rental budget. Main must establish fresh bounded authority and custody/Stop supervision before any launch.

The native path measures teacher and complete student episodes, including snapshot copying and digest checks; saves teacher targets/features and final model/optimizer/RNG artifacts; verifies checkpoint tensor/optimizer readback; and records failure work without retry. It unloads the teacher before profiling students. A state fork has live, saved and branch copies—three student states, not one. Peak allocated/reserved CUDA memory and whole-process peak RSS must be observed remotely; the generated suite cannot provide these numbers.

Remaining requirements:

1. Execute this finite profile on an admitted host and verify runtime, memory, timing, all counters and failure/custody behavior. No host was contacted in this preparation.
2. Set the actual long-run augmentation, optimizer schedule, feedback cadence, material/noise criteria and total-cost comparisons using measured costs. Two short episodes and fixed crops do not implement the200-epoch programme.
3. Implement competent ordinary/view-matched controls and useful extra training under matched total cost. The current profile includes both-predictor diagnostics, so its wall time is not a clean single-policy production cost.
4. Keep the three research gates separate: non-additive outcomes; better lessons than the additive control; better recognition at declared cost. Flowers remains development/history. Aircraft/CUB admission and independent protocols are not released here.

No native gain, novelty, deployment promotion, hardware minimum or full-study execution readiness is claimed.

## Evidence, rubric, self-review and handoff

Rubric impact: implementation depth, controlled experimentation, reproducibility, mathematical reasoning and limitations. Attribution: Initiator's fixed-size contrast/additive-gauge correction; archived Compact/DINO/KD implementations and literature credited in the linked reviews. Files changed: new isolated image-profile module/tests/README, implementation plan, this report, source/metadata/evidence kit and compact project records. Historical source modules and Phase I findings were not edited.

Main performed one combined source/control review after stabilization; no independent-person acceptance is claimed and A/B/C remain on hold. Skills influenced the work through tests-first implementation, targeted failure diagnosis, existing worktree reuse and evidence-before-completion checks. The next handoff is **bounded native profiling**, not another model experiment or permission to run the full programme. Human academic review remains required before submission.

Source custody: [archive](../../outputs/phase_ii/teaching_profile_20261017/teaching-profile-v1.tar.gz), [all-member verification receipt](../../outputs/phase_ii/teaching_profile_20261017/package-verification.json), [cohort](../../outputs/phase_ii/teaching_profile_20261017/cohort.json), [input-byte verification](../../outputs/phase_ii/teaching_profile_20261017/input-verification.json). The receipt—not this narrative—is the source of exact final archive size, count and SHA256.
