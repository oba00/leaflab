# Phase II teaching-policy source specification v1

17 October 2026 · Approved direction, source milestone only · Main owns implementation

## Claim and scope

Test whether modeling interactions among teaching views improves selection and recognition beyond a budget-matched additive policy. This version implements the finite episode, mathematical checks, shared-record predictor comparison and generated demonstration. It does not launch the 200-epoch image study. Phase I remains complete; Flowers test is exposed. The ambitious full-backbone programme and future task replication remain as recorded in [the review](PHASE_II_TEACHING_POLICY_REVIEW.md).

The Initiator's latest correction is controlling: pairwise network coefficients do not identify interactions. The mathematical deduction below is credited to the Initiator's supplied analysis; Main implements and verifies its consequences. No originality or empirical benefit follows.

## Frozen source contract

- Candidate pool: 16 stable view IDs; exactly 4 selected detail views. Compact's separate ten-view recognition path remains unchanged.
- One anchor photograph per feedback episode; all non-anchor teaching items, their view assignments, labels and ordering remain fixed.
- Teaching and probe records must have split=train and disjoint image and known-group IDs. Validation/test entries fail before any model call.
- One temporary step of the live AdamW optimizer using its existing moments, parameter groups and current learning rate. No virtual-rate multiplier. Unsupported optimizer families fail closed in this version.
- Snapshot/fork parameters, all registered buffers including nonpersistent buffers, gradients, named parameter flags, module modes, optimizer, scheduler, scaler, Python/NumPy/Torch CPU and available CUDA RNG streams, and explicitly registered generators. Temporary forks restore caller RNG and live state on success/failure. External hidden mutable objects are outside the adapter contract and prohibited.
- Probe uses model.eval() and inference_mode, with a fixed adapter-defined recognition procedure. Teacher outputs and controller features are detached and fixed for the episode.
- Source cadence: feedback after every 20 real student updates; one initial random-teaching epoch before policy use; 200 epochs is the intended matched programme. These are engineering defaults, frozen for this source version, not selected scientific optima. The generated demonstration uses finite generated episodes rather than running that schedule.
- Menu: one fixed-size contrast quartet, then a reference four-set and four additional sets sampled uniformly without replacement from the remaining four-sets. Nine unique sets total. Quartet sampling is uniform over stable IDs using an isolated deterministic episode RNG; both policies get the exact menu. The reference draw is conditional on excluding the quartet, not an independent draw with collisions silently dropped.
- Two common-random repeats per menu from the same live snapshot. Repeat seeds are declared, not chosen after outcomes. Every candidate uses the same repeat seed; both repeats are charged. Utility is reference probe loss minus candidate probe loss.
- Policy scores for all nine sets are sealed before outcomes are observed. Lexicographically smallest sorted view-ID tuple wins exact ties. Current episode observations may enter fitting only after the real selection/update they inform has committed. `Observation.record` remains unavailable until `commit` applies the sealed selection to the same learner snapshot and batch. Failure restores state and does not release feedback or silently retry. This is an API ordering guard, not a security boundary against hostile Python. The core does not autonomously run a real-image student queue.
- All candidate features and episode state are computed before selection and immutable across the menu. Features may depend on the full pool, but cannot depend on the selected subset or current probe outcome.
- Offline partitioning groups all records sharing a learner snapshot together, even across repeated probes. No row-wise split. Train/assessment populations must also have distinct episode IDs.
- Online policies own separate learner trajectories. Utility labels cannot be copied from another learner as if they were freshly measured for the current one.
- No new loss component, added run matrix or expanded dataset acquisition.

## Fixed-size observed interaction

For disjoint T,a,b,c,d, with |T|=k−2:

\[
\Delta_T=U(Tac)+U(Tbd)-U(Tad)-U(Tbc).
\]

Every additive constant and individual-view contribution cancels. Under the normalized pairwise predictor, h(i,j)=u_i+u_j contributes (2/k)Σu_i and is additive; shifting h by u_i+u_j and a_i by −2u_i leaves predicted utility unchanged.

The implementation reports observed Δ, each paired repeat and repeat spread. A tolerance check is a numerical diagnostic, not a significance test or a practical-effect threshold. No semantic complementarity follows merely from a nonzero Δ. The random reference cancels from the contrast. A zero sampled contrast does not establish global additivity.

## Predictors and fairness

Use utility regression with fixed features. The additive predictor computes an intercept and a mean of per-view terms. The interaction predictor appends symmetric, elementwise pair-product features averaged over unordered pairs. Both use ridge regression from identical episode records and a common deterministic search menu. For the initial transparent source comparator, the additive model receives extra per-view squared features to match feature-column count: [1, mean(x), mean(x²)] versus [1, mean(x), mean(x_i*x_j)]. The per-view features x include permitted episode state by fixed broadcasting. Each has 1+2d trainable coefficients, the same ridge value, solver and feedback.

This finite feature comparator is the first executable baseline, not a claim that these feature families are universally equally expressive or that a nonlinear controller has been implemented. A future learned feature extractor would be a versioned change. Ridge defaults to 1e−6 with an unpenalized intercept; no grid is run in this milestone. Candidate IDs/order are never learnable features.

Broadcast episode state alone contributes set-constant terms in this transparent feature design. Learner-dependent ranking requires explicitly declared learner-conditioned per-view features from the later adapter; this core does not claim to implement that native feature extraction. Both predictors must receive the identical fixed features.

An offline report includes regression error, chosen-set observed utility and regret relative to the best set in the recorded menu. The latter is a labeled offline diagnostic; it is not an automatic oracle policy. All measures use held-out snapshot groups. Online student recognition remains a separate unmeasured milestone.

## Work accounting

Count teacher-view observations, student candidate-view observations, recognition examples, temporary-step attempts/completions, probe-forward attempts/completions and examples, policy set scores, pair evaluations during fitting and prediction, regression rows, controller fits, real-step attempts/completions, menu constructions/enumerated sets and failure events. Count actual calls rather than infer missing work. Common precomputation is recorded once with ownership; comparisons disclose shared versus per-policy costs. The generated command's outer wall time includes construction, observations, real steps and fitting; per-episode time covers score sealing and temporary observations only. Failed episode work remains charged. Counters are not rolled back with model state. Native cost parity is not established by matching coefficient counts or menu size.

An adapter must obtain counted teacher/student observations through the ledger; an arbitrary external model callback cannot be audited for hidden work by this core. This limitation prevents claiming full native cost verification before the actual image adapter exists.

## Generated acceptance and boundaries

Generated cases must reject: nonadditive labels fitted exactly by an additive model, pair coefficients mistaken for evidence, set-conditioned additive inputs, current-feedback fitting before score sealing, leaked snapshot partitions, forbidden image/group splits, non-anchor mutation, duplicate IDs/sets and nonfinite outputs. They must verify candidate-order invariance, gauge equivalence, zero additive contrasts, nonzero known interactions, live-state restoration after success and exceptions, genuine optimizer-moment use and all counted work.

Real data, teacher/native image adapter, full training loop, native CUDA/scaler parity, exact long-run optimization recipe and cost/profile remain separate. No asset-loader or rental command is included. A generated-only command produces an inspectable JSON result; it cannot load user images or checkpoints.

Temporary snapshots must be taken at completed-step boundaries. The source step uses ordinary AdamW without gradient clipping/accumulation; a registered scheduler advances per step. Full scaler restoration includes internal per-optimizer stage bookkeeping, which ordinary `state_dict` omits. This is verified with enabled CPU scaling on PyTorch 2.11.0, not guaranteed on other runtimes. Registered tensor values, gradients, flags and modes are protected; structural mutation, external hooks and hidden callback state are prohibited. The actual image-training adapter must pass admission before this state contract is relied upon with real models.

## Provenance and handoff

Evidence: [review and checked prior work](PHASE_II_TEACHING_POLICY_REVIEW.md), plus the Initiator's fixed-size contrast and gauge deduction in the current request. Rubric: technical depth, experimental validity, reproducibility, critical discussion. Main self-review only; A/B/C hold. Files: new isolated source/tests and plan/readiness/records, without changes to Phase I code or results. Handoff: generated implementation evidence and explicit remaining native-study requirements.

