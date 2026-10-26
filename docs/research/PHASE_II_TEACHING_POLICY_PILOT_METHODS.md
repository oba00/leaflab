# Teaching-policy pilot — methods and verification

2026-10-20 09:22:50 UTC: final frozen protocol, reductions and custody are complete; historical progress below is retained.

The frozen R/A/N/C × 17/29/43 design completed 60 epochs and 5100 real updates per fixed run (61,200 total), with batch 12, 233 feedback episodes and 13 curve epochs per trajectory. Retained four seed-17 runs were restored and challenged sequentially on CUDA; eight seed-29/43 trajectories were fresh. Matched initialization, 148 parameter/gradient tensors, 296 optimizer moments, full learner/optimizer/RNG receipts, endpoint and budget-checkpoint sizes/SHA, saved episode bindings and cost arithmetic were checked. There were 2796 feedback episodes and 156 curve prediction sets. No new teacher forward or test-image access occurred.

The three original random continuations finished at 17: 12803 total updates; 29: 12805 total updates; 43: 12790 total updates. Each stopped during epoch 151, below the 200-total-epoch cap; the stored loop counter 152 is not an additional trained epoch. They added 23,098 updates: 84,298 logical updates including retained work, or 63,898 newly executed here. All nine learned-budget comparisons satisfy random predecessor cost ≤ learned budget < next-update cost, with verified saved checkpoints. Continuations include their fixed-random costs cumulatively and must not be added again to the corresponding fixed costs. Diagnostic costs are reported separately; standalone cost is shared teacher/preparation plus non-diagnostic buckets. This is time accounting, not a price or end-to-end operational savings claim.

Main reran the exact source-pinned frozen JSON/NumPy reductions without training or tensor deserialization, capturing the result in memory rather than overwriting assessment.json. An audit-reader residual-field mismatch and sorted-JSON object order were diagnosed; restoring the runner's explicitly required R/A/N/C-by-seed execution order made the complete assessment exactly equal. This is a Main post-hoc rerun of the same implementation, not an independent algorithmic or human review. Earlier separate fixed-endpoint arithmetic checks remain retained. The complete live-memory and registered-worker/stage receipts also reconcile.

Paired inference uses 10,000 within-class photograph bootstraps with seed 20261017, carrying the three trained-seed outcome vector together. Intervals are conditional on these three trained seeds. The adjusted one-sided lower percentile is 0.05/3 within each three-comparison family; nominal two-sided 95% intervals are shown separately. No inference treats 3060 image-seed outcomes as 3060 independent photographs.

[Final evidence and custody](PHASE_II_TEACHING_NORMALIZED_STUDY_RESULTS_20261020.md). Main's audit is not independent human review; no positive scientific approval is inferred.

20 October 06:15 UTC: cubic43 completed the unchanged 60-epoch/5100-update schedule,
233 feedback episodes and 13 curve epochs. One strict summary read and one opaque
endpoint hash matched the saved native CUDA receipt. Eleven checks passed,
including matched seed43 initial parameters, cost arithmetic and zero new teacher
forwards. Evidence: release4/cubic43-milestone.json. All 12 fixed endpoints are
verified; earlier receipts are retained. The same worker has entered the original
random-only cost continuations, without changing the frozen training recipe.
Full prediction/metric/continuation/scientific and terminal audits remain pending.

20 October 04:52 UTC: nested43 completed the unchanged60epoch/5100update schedule,
233feedback episodes and13curve epochs. One strict summary read and opaque endpoint
hash matched its saved native CUDA receipt. Eleven checks passed, including matched
seed43 initial parameters, cost arithmetic and zero new teacher forwards. Evidence:
release4/nested43-milestone.json. Total11/12 fixed endpoints; full prediction/metric,
continuation and terminal audits remain pending. Earlier receipts remain retained.

20 October 03:11 UTC: additive43 completed the unchanged60epoch/5100update schedule,
233feedback episodes and13curve epochs. One strict summary read and opaque endpoint
hash matched its saved native CUDA receipt. Eleven checks passed, including matched
seed43 initial parameters, cost arithmetic and zero new teacher forwards. Evidence:
release4/additive43-milestone.json. Total10/12 fixed endpoints; full prediction/metric,
continuation and terminal audits remain pending. Earlier receipts remain retained.

20 October 01:41 UTC: random43 completed the unchanged60epoch/5100update schedule,
233feedback episodes and13curve epochs. One strict summary read and opaque endpoint
hash matched its saved native CUDA receipt; ten checks passed, including cost
arithmetic and zero new teacher forwards. Seed43 initial hash is recorded for later
same-seed comparison. Evidence: release4/random43-milestone.json. Total9/12 fixed
endpoints; full prediction/metric/continuation/terminal audits remain pending.

20 October 00:27 UTC: cubic29 completed the unchanged60epoch/5100update schedule,
233feedback episodes and13curve epochs. One strict summary read and opaque endpoint
hash matched its saved native CUDA receipt. Eleven checks passed, including matched
seed29 initial parameters, cost arithmetic and zero new teacher forwards. Evidence:
release4/cubic29-milestone.json. Total8/12 fixed endpoints; full prediction/metric,
continuation and terminal audits remain pending. Earlier receipts remain retained.

19 October 22:57 UTC: nested29 completed the unchanged60epoch/5100update schedule,
233feedback episodes and13curve epochs. One strict summary read and opaque endpoint
hash matched its saved native CUDA receipt. Eleven checks passed, including matched
seed29 initial parameters, cost arithmetic and zero new teacher forwards. Evidence:
release4/nested29-milestone.json. Total7/12 fixed endpoints; full prediction/metric,
continuation and terminal audits remain pending. Earlier receipts remain retained.

19 October 21:22 UTC: additive29 completed the unchanged60epoch/5100update schedule,
233feedback episodes and13curve epochs. One strict summary read and opaque endpoint
hash matched its saved native CUDA receipt. Eleven checks passed, including matched
seed29 initial parameters, cost arithmetic and zero new teacher forwards. Evidence:
release4/additive29-milestone.json. Total6/12 fixed endpoints; full prediction/metric,
continuation and terminal audits remain pending. Earlier receipts remain retained.

19 October 19:54 UTC: random29 completed the unchanged60epoch/5100update schedule,
233feedback episodes and13curve epochs. A one-time strict summary read and opaque
endpoint hash matched the saved native CUDA receipt; ten milestone checks passed,
including cost arithmetic and zero new teacher forwards. Evidence: release4/
random29-milestone.json. Total5/12 fixed endpoints; no checkpoint deserialization or
completed replay. Full-study prediction/metric/continuation/cost audits remain due.

19 October18:39UTC: the reviewed operational recovery now runs on the same host.
All four completed seed17 learner/optimizer/fullstate/RNG endpoints were restored
and challenged on CUDA without replay; fresh random29 reached38/5100updates,
0newteacherforwards. Total fixed endpoints complete remains4/12. Engineering and
state-preservation gates passed; final measurement/selection/recognition/cost and
continuation audits remain open. This is no new novelty/new-task or Flowers
recognition-benefit claim; old failed random29CostBook stays unknown, not inferred.
Evidence:telemetry-gap-review/release4/{actual-startup,first-progress}.json.

19 October18:29UTC: reviewed monitor-stage and exact-worker cancellation repairs
passed their affected Linux engineering gates once; all generated workers reaped,
new small evidence copy byte/strictJSON verified. See telemetry-gap-review/release4/
linux-results/copy-proof.json. Study still4/12fixed/no newtraining; retained4/fresh8
await fresh actual admission and four native CUDA/fullstate/RNG challenges. This
adds no selection/recognition/novelty/new-task proof, does not close the unknown
failed random29CostBook, and changes neither the102classrows nor scientific gates.

19 October17:58UTC: controlled LinuxCPU-only cancellation experiments are new
ENGINEERING evidence only: wrapper-signalled modes ended-9at5s; exact worker-only
SIGINT allowed clean7s drain/parent0/allownedabsent. Their two unique small
source/log/summary copies are size/SHA/strictJSONverifiedonce; see telemetry-gap-
review/{timeout-signal-main-result,worker-signal-main-result}.md. Parallel isolated
recovery4/cancellation4/monitor4 remain undeployed and do not change science.
4/12fixed endpoints complete; failed random29partial4972 is not an audited exact
resume or closed failed CostBook. All102historicalclassrows, final scientific
hurdles and price-free cost distinctions remain unchanged; no selection/recognition/
novelty/new-task benefit, historicalsender or GPUfault is established. Flowers is
still development only. Next: proportional composed verification/independent
review and actual fresh admission, retaining all4completed without replay.


19 October17:23UTC: Main boundbytecustody preserve/copy/verify all0 once;
2666payloadfiles/2667closedreadbacks/2482strictJSON/69710JSONLrows. Actualarchive,
authority, operatorinventory, terminalfailure and destination bindings reconcile
without scientificassetsdeserialization; proofc39882c4c9f4846bbf09666e62b1838bfc7573e1351fa1e6ccf5c620c519c756.
Generated diagnostic module executes exact frozen telemetry with fakeboundary/
clocks only; Main15checks0.38s/internalreview ACCEPT, not a productionfix or native
evidence. No stage attribution/exactpartialresume/completefailedCostBook inferred.
Cancellation-topology testing is separate, no science or3s/10s policychange.

19 October16:54UTC: Main observed actual outputfix2 failure, then read terminal,
progress and selected telemetry fields via pinned remote Python without tensors.
4/12fixed endpoints retained; random29 progress4972/5100epoch59feedback227 remains
partial. Timeoutparent-9/controller1 and all_reapedtrue are recorded, GPU currently
idle/responsive.16.35s recovery age is measured from accepted full/RAM evidence,
not command start. Failure handler was interrupted and lacks current/state:
no exact partial learner/optimizer/RNG/episode/cost recovery claim. Source science
unchanged; no native retry/hotpatch. Failure-only byte custody and audits pending;
engineering, measurement, selection, recognition and cost gates stay distinct.

19 October15:44UTC: Main read cubic17's strict JSON summary/opaque endpoint once:
5100updates/60epochs,233episodes at445..5085 by20,13curve epochs0..60. Endpoint
18169127B SHA872dda667287b6cf9776541fc536ba7d3aba8b2d74c5c578ceacaaf175e83c81
matches native verified readback; summary9260824B SHA
e1ecb21cdfc2157e04c994033fc7759d41fb0adefb9566c1aefaa256da53cba5.
Matched initialization, CUDA/noCPUfallback, real-completion counts and cost
arithmetic pass; recorded new teacher forwards0. This records4/12fixed endpoints.
Random29 continues; final full-state/RNG/prediction/metric/cost/continuation and
custody audits remain. No model load or scientific replay was performed.

19 October14:11UTC: Main read nested17's strict JSON summary and opaque endpoint
bytes once:5100updates/60epochs,233episodes at445..5085 by20,13curve epochs0..60.
Endpoint18169127B SHA80bd1301ed3888a06b75f23b6eaeaa637bd41a67d6470809601872ba084073f1
matches native verified readback; summary9261302B SHA
32bbe0d259f9be373da6ab65955f187bdf2a71627607ad1f25d1aab9ec6b7878.
Matched initialization, CUDA/noCPUfallback and cost arithmetic pass; all buckets
record0newteacher forwards. This bounded inspection records3/12fixed endpoints.
Cubic17 continues; final full-state/RNG/prediction/metric/cost/continuation and
custody audits remain. No model load or scientific replay was performed.

19 October12:39UTC: Main inspected additive17's completed summary and opaque
endpoint bytes once:5100updates/60epochs,233episodes at445..5085 by20,13curve
epochs0..60, endpoint18169127B SHAa0331a84bbcffb063ce13ec65115f7bfcd4c644954259d140d1250b29a7d022b
matching its native verified readback. Cost bucket sums reconcile and all recorded
new teacher forwards are zero. This was JSON/byte inspection, not another model
load, training replay or complete scientific audit. Nested17 continues unchanged;
final full-state/RNG/prediction/metric/cost/continuation and custody gates remain.

19 October11:03UTC: distinct outputfix2 was issued once with unchanged scientific
settings and a0.272s-old resource/context observation. The reviewed continuous
observer→authority→readback→launcher sequence enforces60s helper freshness and
retains native120s admission; these are not healthy runtime cutoffs. Exact original
random17 CUDA learner/optimizer/RNG readback passed before45 fresh additive updates.
Strict second-failure lineage is authority/decision/context bound, preserving both
failed physical costs. No completed-run replay, exact partial-resume claim,
new teacher forwards/test access or changed scientific protocol occurred.

19 October10:43UTC: a second operational failure at4516updates is retained in
verified custody. The new isolated file scanner anchors no-follow directory
generations, tolerates only vanished descendants during atomic replacement and
retains real nonregular/error/cap rejection.26 actual Linux tests pass; the native
offending pathname was unlogged, so exact causality is not claimed. Any next entry
must bind both failed attempts and reuse only completed random17; no exact partial
resume, changed science, teacher extraction or test access is authorized. On a
different host, old physical timings cannot silently serve as its cost control.

19 October08:48UTC recovery addendum: human-authorized telemetryfix1 was issued
once at08:44:26UTC. Its reviewed operational change permits recovery from ordinary
GPU-query timeouts within the existing10s fresh-evidence gap, without accepting
partial/stale evidence or weakening identity/resource checks.95 combined tests
and3 launch-helper regressions passed. A distinct recovery authority binds exact
custodied random17 reuse plus eleven fresh trajectories. Native complete learner,
optimizer and RNG restore/readback passed onCUDA before additive17's new updates.
Interrupted additive17 is restarted, not claimed exactly resumed; its old partial
work remains separate physical failed-work accounting. R/A/I/C×17/29/43,
60epochs, batch12,5100updates each and the original random-only cost continuation
are unchanged. No new teacher forwards/test access or Mac tensor execution.
Current188updates/epoch3 are progress, not final scientific acceptance/custody.

19 October08:11UTC terminal addendum: scientific settings remained frozen, but
the single study ended after the monitor treated one3s nvidia-smi query timeout
as fatal. Exact negative process statuses, partial checkpoints and nullsummary
are retained;1087Macreadbacks verify preservation without tensor execution, not
scientific acceptance. No monitor patch, exact resume or replay was implemented.
The [failure report](PHASE_II_TEACHING_NORMALIZED_STUDY_FAILURE_20261019.md)
separates observed cause, unknown SSH/return120 causes and prospective recovery.

19 October06:45UTC partial-execution addendum: random-17 is the first and only
completed trajectory in the new12-trajectory normalized-cache study. It followed
the declared60 epochs/5,100 updates/233 feedback episodes and wrote13 curves
covering epochs0,5,…,60. Its measured physical, diagnostic-subset and standalone-
accounting durations are4,353.126424338901s,1,508.2898240380455s and
4,145.238825222856s, respectively. Standalone accounting retains the historical
shared-teacher charge; the actual trajectory reused teacher observations and
records zero new teacher forwards. The normalized cache contains3,060 entries /
38,077,562,880 bytes with zero evictions. The first CUDA audit places148 model
parameters,148 gradients and296 optimizer-moment tensors on CUDA and reports no
CPU fallback.

Main independently matched the current-host endpoint hash to its native readback
declaration and separately recorded the closed summary's size and hash, without
comparison to a prior independent summary pin. Whole-study custody has not been
issued. Additive-17 was still active
at epoch1/update64 under the same worker lineage, without a terminal summary.
These are partial execution facts, not an all-arm timing estimate: random-17
must not be extrapolated over the remaining11 trajectories. No method setting,
historical result or scientific acceptance rule is changed.

19 October05:34UTC Main release update: actual dual-custody consumer, positive
ordinary-path assessment and fresh same-container hardware/RAM/disk observation
preceded distinct hash-bound engineering decision and authority; study23375 was
issued once. R/A/I/C×17/29/43,60epochs,batch12 and original random cost continuation
are unchanged. Real updates and CUDA JSON audits confirm active training, not
scientific completion. Current admission uses76GiB conservative construction,
actual cgroup-aware headroom and8GiB live outside reserve; old44GiB planning/RSS
labels below are historical, not the current policy or a healthy-work kill rule.

19 October native-timing addendum: the normalized CPU-float32 preparation cache
retained the fixed source/settings and passed the completed37-prefix-plus-nine
continuation as46 accepted cases/47 physical receipts,20 exact comparisons,46
checkpoint readbacks and180 CUDA audits with no CPU fallback. The old physical
case38 remains a failed, excluded receipt. Two orderings measured warm complete
paths of13.35342845087871s and13.54303748998791s for v1 and10.408556561917067s
and10.765774925006554s for the candidate. The predeclared price-free assessment
uses the observed0.143053361348575s ordinary-update saving and charges the full
57.36792207835242s extra cold preparation once: `57.36792207835242 /
0.143053361348575 = 401.02463540556215` ordinary updates to break even, and
`5100 * 0.143053361348575 - 57.36792207835242 = 672.20422079938` seconds modeled
net saving for one5,100-update ordinary path. This arithmetic does not estimate
the whole twelve-trajectory study or subtract feedback, diagnostic, fitting,
evaluation, storage or orchestration work. No historical timing is rewritten,
and no custody or new study launch is claimed by this methods addendum.

19 October local-candidate addendum: normalizedCPUfloat32 banks replace repeated
preparation using the exact original arithmetic; whole26teaching/10validation
views are cached, probes uncached, every trajectory/continuation starts cold.
No batch/precision/thread/model/optimizer/sampler/policy/metric/teacher/split/RNG
setting changes. A36GiBcache+8GiBreserve is admitted from44GiB effectiveRAM;
no normalized disk cache or serialized-cache timing subsidy. Only generated
local parity/wiring and byteclosure are verified so far. Future new-host native
fullstate/CUDA/peakRAM/cold-amortized timing must pass before a uniform fresh12.
The preserved old partial is not resumed or spliced into new cost measurements;
historical methods/results below remain unchanged. See the local handoff in
[engineering findings](PHASE_II_TEACHING_GPU_CHECK_FINDINGS.md).

19 October02:47Shanghai addendum: the prospective12-run attempt was intentionally
cancelled by the user after1964 random17updates; no new fixed endpoint completed.
Its checkpoint/optimizer/RNG and all unique evidence are verified off-instance,
and exact56556307 is providerInactive after one authorizedStop. The preserved
method/source/settings and old176case checks are not retroactively altered.
The next preparation optimization is a separate local/generated-only version:
exact normalized CPU tensors cached in boundedRAM, uncached probes and cold
reset pertrajectory. No actual new native source/equivalence/speedup is yet
claimed. A future fresh uniform study must pass separate native input/fullstate,
CUDA, resource and whole-path timing gates; partial old/new timings are not mixed.

17 October 2026 · Methods actually used by sealed v1; partial study

18 October18:07UTC addendum: explicit human acceptance of uncertain runtime
changes only prospective launch admission, not the method or saved timing test.
The approved12 remain R/A/I/C×17/29/43,60epochs,batch12, identical splits/metrics/
RNG and original conditional cost-continuation200-epoch cap. Teacher observations
are reused, not extracted. Real-progress stall/resource protection replaces
healthy elapsed-time termination. The disk budget fits the retained32GiB host;
native release admission is active, not a new scientific result. [Evidence](PHASE_II_TEACHING_GPU_CHECK_FINDINGS.md).

18 October17:29UTC current-host addendum: the unchangedv1/optimizedv3 engineering
validation now covers all176 cases using verified170-prefix reuse plus six new
cases. All20 exact comparisons,176 checkpoint readbacks and1,662 CUDA audits
pass, with a clean new parent exit. Real callback progress replaces elapsed
planning-time termination in the operational wrapper. Scientific methods below,
including source pins, batch12,60epochs, splits, metrics and RNG behavior, remain
unchanged. No new teacher extraction or12-run study occurred. The complete timing
forecast fails stability/calibration; [current engineering evidence](PHASE_II_TEACHING_GPU_CHECK_FINDINGS.md)
separates that limitation from successful correctness and backup verification.

18 October15:50UTC current-host addendum: the unchangedv1/optimizedv3 check on
56556307 ended at170/176 with20 exact comparisons. Deadline cleanup and an
unattributed-9 worker exit prevent the prepared continuation; no12-run study,
teacher extraction or scientific-setting change occurred. GPU retained, failure
custody pending. [Current engineering evidence](PHASE_II_TEACHING_GPU_CHECK_FINDINGS.md).

## VM engineering closeout — 18 October,09:35UTC

The newer3090VM diagnosis repairs pre-work pidfd admission and strict shutdown
monitoring without changing any scientific method below. ActualLinux coverage
is303 originalpasses plus one separately repaired portable-fixture pass; the
original303/1 failed suite remains preserved. Three tiny owned CUDA-context
fixtures and exact integer-driver readback pass, but no real model/image or
scientific runtime was run. Both4090/3090 are now independentlyStopped after
verifiedMac custody. Older running-state addenda describe their historical
timestamps. No new endpoint, class row, measured speedup or full-study forecast.
See [VM methods, diagnosis and closeout](PHASE_II_TEACHING_VM_DIAGNOSIS_20261018.md).

## Retained-host recheck addendum — 18 October, 08:16 UTC

The later v11 engineering check on retained instance56505236 failed after147
accepted/148written cases, with20exact v1/v2comparisons and1,452CUDAaudits.
Its byte/JSON failure evidence is preserved; the original Mac verifier's four
checkpoint-path assumptions are separately disclosed, not recoded as success.
The GPU stays running. A fresh human decision authorizes a local monitor repair
and one new optimized check, not a scientific-settings change or a passed study.
All methods below remain unchanged and no new endpoint/cost continuation exists.
See the [retained-host report](PHASE_II_TEACHING_RETAINED_GPU_CHECK_20261018.md).

## Engineering recheck addendum — 18 October

The later v2preparation revision retained scientific settings and was checked
against v1under the pinned Linux/CUDA runtime. Thirty equivalence cases yielded
20exact comparisons;45native state-readback receipts and227CUDA audits are retained.
The monitor failed before complete timing/trace/forecast acceptance, so the
separate teacher-reuse study wrapper was not deployed. No new teacher extraction,
cost continuation or fixed endpoint occurred. These checks do not alter the
methods or results of the historical study described below. The separate
[check methods and custody report](PHASE_II_TEACHING_GPU_CHECK_FINDINGS.md) records
the failed gate, exact source/runtime scope and verified shutdown.

## Design and populations

The prospective [pilot protocol](PHASE_II_TEACHING_POLICY_PILOT_PROTOCOL.md) and archived executable configuration govern this report. Four independent policies were scheduled for seeds 17, 29 and 43: seeded random (R), additive (A, 17 coefficients), nested interaction (I, 25), and cubic-additive control (C, 25). Initial weights, epoch order, augmentation, menus and optimizer schedule match within seed. This is not an ensemble. Only seed 17 completed all four arms; random-29 is partial.

Official train and validation splits each contain 1,020 photographs over 102 labels; validation support is ten/class. The 6,149 test photographs were excluded from pilot inputs. Train-only duplicate-group exclusions use transitive components of known exact and near-candidate duplicate edges; these are conservative image groups, not known subject identities. Validation labels do not enter training probes or controller selection. Flowers remains previously used development/history, not a new independent task.

## Student and teacher

The student is original ten-view Compact with pinned ImageNet MobileNetV3-small initialization and fresh 102-class heads. All encoder/head parameters train; BatchNorm running statistics remain frozen. Ten-view recognition uses a whole-image overview and nine spatial detail views, direct PIL bilinear resize to 224, fixed normalization, and the arithmetic mean of branch probabilities. The reported NLL is independently reconstructed in float64 from the stored branch logits.

The fixed endpoint is 60 epochs, batch 12, 85 updates/epoch and 5,100 real updates/trajectory. AdamW uses head LR 1e−3, encoder LR 1e−4, weight decay 1e−4, betas (0.9,0.999), epsilon 1e−8. Five-epoch linear warmup lasts 425 updates, followed by cosine decay to 1% peak. There is no mixed-precision scaler, clipping or gradient accumulation. Forward/update arithmetic is float32; per-photo probe loss/contrast reduction is float64.

The unchanged objective combines ordinary global KD at temperature 4 and alpha 0.25 with 0.25 times the mean same-view temperature-4 KD over four selected crops. No policy-regression term enters the student loss.

Frozen generic DINOv2-B/14 and its retained train-fitted task head provide teacher targets. Sixteen candidate crops per training photograph comprise four distinct positions at each square side fraction 0.35, 0.50, 0.65 and 0.80 of the shorter decoded side. Geometry is committed before teacher scoring and keyed by photograph ID with seed 20261017. Train-seed/epoch/photo-keyed horizontal flips are shared by teacher and student, with mapped coordinates. Teacher inputs use the retained 448-pixel transform per whole/candidate image. Both flip states yield 1,020 × 17 × 2 = 34,680 train-only observations, computed once and identity-pinned. The teacher is unloaded before student trajectories. Its state-unchanged and target/head checks passed.

## Selection and real feedback

Each teaching image has a nine-set menu, each set containing four of sixteen candidates. Eight features describe normalized crop position and teacher/student uncertainty/agreement; learner-conditioned features are recomputed from the current pre-outcome state. Cold/warmup selection is matched random. After five completed feedback episodes, learned policies fit their own earlier history; divergent learners never borrow another learner's observed utility.

Feedback occurs every 20 post-warmup real updates, starting at 445, for 233 episodes per complete trajectory. One least-used eligible anchor receives credit while the other eleven teaching choices remain fixed. Twenty-four training probes are sampled without replacement, excluding every teaching photograph and duplicate group; probe class order is seed-keyed. Probe recognition is unaugmented and chunked at 12.

Every candidate is evaluated by one actual AdamW step from the identical snapshot under each of two common-random seeds: 18 temporary steps/probes per episode. The first episode in each of three stages repeats one seed for numerical diagnostics, adding 27 temporary steps/trajectory. Total temporary steps: 4,194 + 27 = 4,221 per complete arm. Registered parameters, gradients, modes, buffers, optimizer/scheduler and RNG are restored on success or failure. The selected live update is committed once; outcomes become available to fitting afterward.

Controller ridge choices are 1e−8, 1e−6, 1e−4. Earliest 80% of complete snapshot groups fit; latest 20% select, with at least one group on each side. Lower MSE wins, then larger ridge; the selected model refits all earlier completed history. Shadow A/I/C models share the same recorded history for prospective predictor comparisons. They are diagnostic models, not substituted online learners. Retained ranks/nullities are reported rather than equating nominal parameter counts with capacity.

## Predeclared assessment

Recognition curves are saved at epochs 0,5,…,60. Epoch 60 is always the endpoint; no best-epoch selection. Macro recall is the unweighted mean of 102 class recalls, accuracy the fraction of 1,020 correct predictions, and NLL the mean negative log fused probability of the true label.

Quartet contrast is the mean direct per-photo expression −Lac−Lbd+Lad+Lbc. Utility is reference loss minus candidate loss. The numerical floor ε is the maximum observed same-seed per-photo contrast discrepancy with minimum 1e−8. Qualification requires same nonzero repeat sign and minimum absolute contrast exceeding max(10ε, 5% of the larger repeat menu range). Measurement requires at least 20% qualifying in each stage (epochs 6–20,21–40,41–60), at least 30 distinct anchors overall, and no one probe controlling more than half the qualifications under leave-one-out analysis.

Selection requires I to reduce mean prospective menu regret against A and C by at least 5% of mean menu range with positive direction for every seed. Recognition requires I−R, I−A and I−C mean macro recall at least +0.5 percentage points and positive per-seed direction. The declared uncertainty uses 10,000 class-stratified paired photograph bootstraps carrying all three seed predictions, seed 20261017, ordinary 95% intervals and one-sided 98.333…% lower bounds. Missing matched seeds make that procedure unavailable; no substitute one-seed interval is reported. The observed negative seed-17 direction itself fails the required sign condition.

## Cost accounting and incompleteness

Synchronized wall-time buckets retain preparation, features, selection, feedback, fitting, real training, evaluation, storage, initialization, orchestration and diagnostics. Physical time includes every bucket. Standalone method time excludes diagnostic-only feedback for random, shadows and same-seed repeats, and charges the full shared teacher computation once per hypothetical method. Physical teacher extraction occurs only once. Setup/admission/provider lifetime and backup are not algorithm runtime.

All twelve fixed endpoints were required before continuing each existing random student to actual learned-arm time budgets. The declared continuation uses final LR, real updates, last completed states at/below each budget and a 200-total-epoch cap. No interpolation or invented cost-matched predictions is permitted. The present study never reached that phase. A/I/C are update-matched, not exact-total-cost matched.

The historical implementation repeatedly decoded/resized/normalized inputs, prepared unused probe candidates, and duplicated random teaching preparation for diagnostics. The new approved source-only cache/transfer revision is a different engineering revision with identical scientific settings; none of its anticipated savings is retroactively subtracted from v1 timings.

## Execution, custody and verification

The sole native release was 08:09:17.931 UTC on exact instance 56353164, RTX 4090. Teacher extraction completed before students. A planned 13:10:17 interruption saved random-29 at update 1,590; the supervisor reaped the nonzero exit and all owned process groups were absent. Full checkpoint receipts cover model parameters/gradients, flags/modes, optimizer moments/defaults, scheduler and RNG. Four fixed endpoints and the partial failure state passed native readback.

All 4,226 unique payload files were copied to the approved local archive and checked for exact count, size and SHA256 before the single Stop. Public input/environment duplicates were excluded. Provider Exited/Stopped was independently verified at 13:22:42 UTC. Stopped storage was retained; restart availability is not assumed. No further native work or real-image/model/tensor execution occurred on the Mac.

The [report reducer](../../outputs/phase_ii/pilot_56353164_20261017/report_json.py) imports only the Python standard library and reads archived JSON. It does not load tensor checkpoints, images or model code. It independently reconstructs branch-probability fusion and NLL, class totals, corrections/regressions, every retained utility/contrast/range, score/choice ordering, chronological history, group-disjoint probes, selected ridge and retained rank bookkeeping. It checks 56 prediction files (57,120 rows), 990 episodes (430,488 probe losses), 21,990 selection rows and 3,597 fit receipts. This is arithmetic/structural verification, not re-estimation of controller coefficients or another native test. A local helper-import-path collision and two report-schema corrections were resolved before the successful reduction; no remote action or scientific retry occurred.

Raw native archive, source, authority, logs, failures, observations and receipts remain immutable. [Numerical reduction](../../outputs/phase_ii/pilot_56353164_20261017/partial-json-analysis.json), [custody receipt](../../outputs/preservation/teaching_pilot_56353164_20261017/mac-custody-verification.json), [provider readback](../../outputs/preservation/teaching_pilot_56353164_20261017/provider-stopped-readback.json) and [execution history](../../outputs/research_notes/2026-10-17_phase_ii_teaching_pilot_execution.md) provide provenance.

### 18 October retained-host engineering addendum

The later v11 validation on retained instance 56505236 used the same scientific
settings and existing train-only targets, without a new full study or teacher
extraction. It failed at 07:17:35 UTC on an uncaught procfs ProcessLookupError during
worker exit reconciliation: 147 cases accepted, 148 receipts written, 20 exact v1/v2
comparisons and 1,452 recorded CUDA training audits. These short engineering fixtures
are not fixed endpoints or replacements for missing seeds. Timing/trace coverage
and a stable whole-study forecast remain incomplete; no savings are subtracted
from historical method costs. The local v3 preparation revision was not deployed.
GPU 56505236 remains running under the latest human instruction; the old exit
record's Stop wording is not current authority. See the
[retained-check methods/findings](PHASE_II_TEACHING_RETAINED_GPU_CHECK_20261018.md)
for source pins, lifecycle evidence, custody and the no-retry decision boundary.

## Limitations and review

The cutoff yields incomplete replication, not zero-valued missing runs. Probe feedback is training data, not generalization evidence. Small training-probe improvements need not improve validation; negative interaction criteria do not prove global additivity. Memory peaks do not measure sustained GPU utilization. Runtime extrapolation is conditional on observed cadence. Flowers reuse, retained teacher/head exposure and lack of an external task prohibit novelty/new-task/pairing-proof claims.

Rubric: methods rigor, experimental-results discussion, technical depth and implementation/reproducibility. Main performed a combined report/validation self-review; no independent-person or institutional approval is claimed. Files changed: new Markdown reports, JSON reducer/evidence and compact closeout records, not the frozen run. Handoff: [findings](PHASE_II_TEACHING_POLICY_PILOT_FINDINGS.md), [all-class appendix](PHASE_II_TEACHING_POLICY_PILOT_CLASSES.md), human review before any separately authorized GPU check.
