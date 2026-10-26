# Phase II teaching-policy core: implementation and verification

17 October 2026 · Main-only source milestone · Generated CPU checks only

## Outcome

The approved mathematical corrections are incorporated, and a finite additive-versus-interaction core is implemented. **35 generated tests pass.** The source can run isolated temporary AdamW updates, record anchor-set utilities and fixed-size contrasts, and compare two predictors on common records with whole-snapshot assessment splits.

This is **not a complete image-training package or a GPU-run release**. No real teaching utility, Phase II recognition gain or originality has been demonstrated. No photographs, pretrained models, checkpoints or feature files were loaded; no dataset acquisition, SSH/provider operation or accelerator work occurred. Phase I and the tomato demo remain unchanged.

Read the [source specification](PHASE_II_TEACHING_POLICY_SPEC.md) alongside the earlier [research review](PHASE_II_TEACHING_POLICY_REVIEW.md). The Initiator supplied the additive-equivalence deduction and fixed-size interaction contrast; Main implemented the checks and the finite source comparator. Neither selecting sets nor learning from student feedback is presented as novel.

## 1. What was built

The isolated source is at:

`/Users/virayatta/.codex/worktrees/leaf-reference-preparation/vlm_vs_specialized_image_classification/experiments/teaching_policy/`

| Source | Responsibility |
| --- | --- |
| `core.py` | Stable set IDs, fixed-size contrasts, pair-score additive-equivalence residual, immutable features, nine-set menu, equal-width ridge predictors and grouped assessment |
| `episode.py` | Connected learner/AdamW/scheduler/scaler forks, train-only anchor/probe validation, pre-outcome score sealing, temporary outcomes, rollback and feedback release after the real update |
| `generated_check.py` | A finite executable demonstration using random tiny tensors and a small random model; observed-update and separate analytic comparisons |
| `README.md` | Reproduction commands, runtime, prohibited adapter behavior and remaining native boundary |
| `tests/teaching_policy/` | Three focused test modules containing 35 generated checks |

No earlier experiment module was modified. Source work reused the existing isolated worktree without a reset, merge, commit or push. Main remained accountable; persistent A/B/C stayed on hold. This is Main self-review, not independent-person acceptance.

## 2. How the mathematical controls work

The contrast is measured from four equal-sized **observed** utilities:

\[
\Delta_T=U(T\cup\{a,c\})+U(T\cup\{b,d\})-U(T\cup\{a,d\})-U(T\cup\{b,c\}).
\]

Constants and all individual-view terms cancel. The tests cover both two-view algebra and the actual four-view normalization. They also verify that replacing pair scores by `u_i + u_j`, with the corresponding `−2u_i` main-effect adjustment, leaves predictions unchanged. A nonzero pair coefficient is never treated as interaction evidence.

The first comparator is intentionally inspectable: additive `[1, mean(x), mean(x²)]` versus interaction `[1, mean(x), mean(x_i*x_j)]`. Both use the same fixed episode features, identical records, an unpenalized intercept and ridge `1e−6`, with equal coefficient counts. Squared per-view terms do not break additivity. Symmetric pair-product terms give the second model non-additive capacity, not proof of a useful mechanism.

Features are frozen before subset scoring. Full-pool context can be supplied, but selected-set attention cannot be hidden inside the additive features. Broadcast episode-state values alone add set-constant terms in this finite design; a later image adapter must supply declared learner-conditioned per-view features for state-dependent rankings. A learned neural controller has not been implemented.

## 3. Episode and feedback contract

Each source-v1 episode has 16 candidate IDs, four selected views and nine unique candidate sets. Four sets form the contrast. A reference and four alternatives are sampled without replacement from the remaining sets. Both policies see this same menu. Exact ties use the lexicographically first canonical set.

One anchor's views vary. All other teaching records and view assignments stay fixed. The probe must contain different image IDs and known group IDs, all from the permitted training split. Validation/test metadata is rejected before any adapter forward. Declared metadata is checked; actual dataset provenance/admission remains future adapter work.

Every candidate receives one step of the current AdamW optimizer, including its existing moments, parameter groups and learning rate. There is no virtual-rate multiplier or SGD substitution. A registered scheduler advances once per step; no clipping or gradient accumulation is silently added.

The fork copies the connected object graph and restores parameters, gradients, named flags, registered buffers including nonpersistent buffers, module modes, optimizer/defaults, scheduler, full scaler bookkeeping and relevant random streams. Python, NumPy, Torch CPU, already-initialized CUDA streams and explicitly registered generators are covered by the source contract. Only CPU paths were executed here. Snapshots must be taken at completed-step boundaries. Hidden callback state, structural mutation and side-effectful hooks are prohibited, not magically audited.

Policy scores are copied before the first temporary outcome. Two predeclared common-random repeats are made per set; utility is reference probe loss minus candidate probe loss. Each repeat's contrast and spread are retained. Feedback records are released through the public API only after the already-scored choice commits a real update to the unchanged snapshot and batch. Failed updates restore state, do not release feedback and cannot be implicitly retried. This ordering guard is not a security boundary against deliberately hostile Python.

Offline assessment keeps all records sharing a learner snapshot together. The generated collection is one common trajectory with cold-start decisions; **separate diverging online policy trajectories are not implemented by this demonstration**. Future online utilities must be measured on each policy's own student, not copied from a different trajectory.

## 4. Verification evidence

Executed in Python 3.11.15, NumPy 1.26.4, PyTorch 2.11.0 and pytest 8.4.1, CPU float64. No installation was needed. Tests were written before the corresponding interfaces; initial missing-interface failures were observed, followed by focused implementation and regression checks.

Final focused command:

```sh
python -B -m pytest --import-mode=importlib tests/teaching_policy -q
```

Observed result: **35 passed in 4.46 seconds**. This duration is a test-suite observation, not an image-training throughput measurement.

| Requirement | Verified generated behavior |
| --- | --- |
| Exactly additive utility | Balanced fixed-size contrasts cancel to numerical tolerance; both predictors fit a shared representable additive fixture |
| Additive-equivalent pair scores | Checker detects `u_i+u_j`; normalized four-view gauge shift preserves every tested set score |
| Known non-additivity | Nonzero contrast; additive predictor cannot exactly fit the complete constructed outcome table |
| Permutation and ties | Input order leaves scores and selected membership unchanged; exact ties follow the declared rule |
| Fixed features and credit | Immutable features/assignments; no anchor-dependent change to non-anchor assignments |
| Split isolation | Validation/test, overlapping image/group IDs, invalid anchor assignments and cross-learner snapshot identities rejected |
| Feedback timing | Pre-scores exist before adapter calls; public record access blocked before real commit |
| Actual optimizer | Copied live moments yield the same next step as a connected AdamW clone; optimizer history is not reset |
| State rollback | Success, forward failure, probe failure, real-step failure, parameter-flag mutation and nonpersistent-buffer mutation restore registered state and RNG |
| Scaler failure | An enabled CPU scaler's mid-step nonfinite-gradient failure is rolled back; the next valid update succeeds |
| Work and assessment | Attempts/completions, probes, teacher/candidate work, menu enumeration, policy scoring, fitting pairs and whole-snapshot splits checked |
| Executable boundary | JSON-only generated command works, repeats reproduce numerical records, native checkpoint argument rejected |

### Defects found and repaired during development

1. Ordinary scaler `state_dict` omits its per-optimizer mid-step stage. An injected nonfinite gradient left that stage set to `UNSCALED`, causing a subsequent update to fail. Inspection of installed PyTorch source confirmed the cause. Full scaler bookkeeping is now copied/restored, with a regression test that actually takes the next step. This relies on runtime internals and needs fresh admission on a different runtime.
2. Optimizer checkpoint loading did not restore the separate `defaults` mapping after injected mutation. Defaults are now restored and included in the state digest.
3. Pair calculations during fitting and menu enumeration needed explicit counters, not only scoring counters. They are now included. Ledger counts still depend on adapters reporting their work honestly; native cost verification is pending.

## 5. Generated outcomes—not recognition results

The retained demonstration contains eight episodes, 144 temporary updates, 144 probe evaluations over 288 generated probe examples, 160 synthetic teacher-view observations, and 11 live updates (three initialization updates plus eight committed choices). It records 1,216 candidate-view observations and 310 recognition-fixture examples. Menu construction enumerates 14,560 four-sets across eight menus; each policy scores the same nine choices per episode. Shared observations are charged once, with later per-policy fitting/search costs recorded separately.

Both predictors fit the same 54 recorded candidate outcomes from six snapshots and are assessed on 18 outcomes from two held-out snapshots. Each has five coefficients in this fixture. These snapshots come from one tiny generated trajectory and are not independent task-level generalization evidence.

| Generated observed-update measure | Additive | Interaction |
| --- | ---: | ---: |
| Utility-prediction MSE | 6.968054752e−7 | 4.753674363e−7 |
| Mean selected utility | 0.000279604271 | 0.000199162165 |
| Mean regret within recorded menu | 0.000739999484 | 0.000820441590 |

The interaction predictor has lower regression error in this fixture but **worse selected utility and regret**. Nothing was changed to make it win. This directly illustrates why regression accuracy, lesson quality and classification must remain separate checks. It is not evidence against—or for—the method on flowers or other real tasks.

A separate analytic pair-product fixture gives interaction MSE `1.929189254e−15` versus additive MSE `0.0644903180`, confirming representational behavior when the truth is constructed to contain that interaction. Those labels are analytic, not measured optimizer outcomes.

Actual generated-update contrasts vary across the two common-random repeats. For example, episode e01 has `−0.000294891592` and `+0.000000831325`. Two repeats and a nonzero number do not establish statistical significance, material real-data interaction or semantic complementarity. Every menu utility, pre-score, repeat seed and contrast is retained in the JSON rather than filtered to favorable examples.

## 6. Evidence and reproduction files

- [Generated results and all episode rows](../../outputs/phase_ii/teaching_policy_core_20261017/generated-results.json)
- [Machine-readable test receipt](../../outputs/phase_ii/teaching_policy_core_20261017/tests.xml)
- [Source archive](../../outputs/phase_ii/teaching_policy_core_20261017/teaching-policy-core-v1.tar.gz)
- [Archive/member verification receipt](../../outputs/phase_ii/teaching_policy_core_20261017/package-verification.json)
- [Implementation plan](../superpowers/plans/2026-10-17-teaching-policy-core.md)

The archive contains source, tests, specification/review/readiness, the plan and generated evidence—not datasets, pretrained weights or runtime packages. Its inventory records exact payload counts, sizes and SHA256 values. The separate receipt records actual member readback and archive identity; the source tests do not substitute for that byte verification.

## 7. What remains before a real pilot

1. Implement the actual Compact/teacher image adapter without changing Compact's ten-view recognition procedure; define the selected-view loss, exact candidate geometry and learner-conditioned features. Generated MSE fixtures are not that implementation.
2. Freeze the full-backbone optimization recipe, 200-epoch schedule, feedback cadence and admitted train/probe grouping. The source defaults of one random warm-up epoch and feedback every 20 updates are engineering choices, not validated optima.
3. Implement separate online learners and the two budget comparisons: equal real training versus equal total training cost. Ordinary/view-matched controls must receive competent training and useful extra compute where the cost protocol permits it.
4. Profile the complete native path and measure repeat/common-random variation with a declared practical/noise criterion, without inflating the temporary learning rate. Only then choose hardware and a bounded pilot.
5. Preserve Flowers as Phase II development/history. Aircraft and later CUB need separate permitted teacher heads and frozen evaluation protocols; CUB needs an internal training-development split. Retraining a controller is not zero-shot transfer.

No extra architectural module, expanded experimental matrix, retraining, test tuning or GPU rental was started. The three gates remain: observed non-additivity; better selection than the matched additive policy; better recognition at declared cost. Success at one cannot substitute for another.

## Review, rubric and handoff

Rubric impact: technical depth, mathematical reasoning, experimental validity, reproducibility and critical discussion. Evidence status: generated implementation behavior verified; native performance, cost parity, mechanism and originality unestablished. Assumptions: correct declared metadata, pure/counting adapters, registered state at completed-step boundaries and the verified local runtime. Files changed: only the new isolated module/tests/README, specification/plan/readiness, generated evidence/packaging and compact project records. Historical Phase I result files were not edited.

Main's combined self-review traced the requested controls to the tests and checked the explicit boundaries above. No independent reviewer or institutional acceptance is claimed. Next handoff is the image-adapter/profiling milestone, not an accelerator recommendation or execution release. Human review remains required before academic submission.
