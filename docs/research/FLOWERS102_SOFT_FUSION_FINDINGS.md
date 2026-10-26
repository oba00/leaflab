# Keep equal fusion: the small adaptive gate did not improve Compact

15 October 2026 · Completed CPU-only saved-score pilot · Exploratory validation evidence

## Executive summary

The approved comparison is complete: four probability-combination rules, three
retained Compact checkpoints and five shared assessment folds. All **45 small
numerical fits converged**, and an independent calculation reproduced every
saved output distribution and all paired correction/regression counts. No GPU,
image processing, neural-model loading or retraining was used.

- **Original equal fusion remains best on mean accuracy: 87.12%.** The global
  weight reached 86.41%, temperatures plus a global weight 86.76%, and the
  adaptive gate 86.44%.
- The adaptive gate lost to original Compact in **all three seeds**. Across
  the repeated seed evaluations it corrected **24** baseline errors but changed
  **45** correct answers into errors: net **−21**, or **−0.69 percentage points**.
- Better probability scores did not establish better recognition. The
  temperature control reduced negative log likelihood in every seed but
  improved accuracy in only one seed. No candidate passed the frozen advance rule.

**Decision: retain original Compact's 50:50 fusion and close this fixed pilot.**
No full-data refit, deployment change, new feature search or GPU restart follows.
The tomato demo and all previous results remain unchanged.

These are not independent test results: the underlying checkpoints were already
selected on these validation photographs, and earlier analysis informed this
proposal. The folds exclude assessment labels from the new fusion fit only.

## 1. What we did

We kept the trained recognizer intact and changed only how its two existing
probability distributions were combined. The overview branch sees the whole
photograph; the existing detail pathway pools the crop information. This study
used their retained numerical outputs rather than running photographs again.

| Condition | What changed | Parameters per seed/fold |
| --- | --- | ---: |
| F0 — equal fusion | Nothing: half overview, half detail | 0 |
| F1 — global weight | One learned overview/detail mixing weight | 1 |
| F2 — temperatures + global weight | Two branch temperatures and one mixing weight | 3 |
| F3 — adaptive gate | A different mixing weight per photograph, derived from six score features | 7 |

F3's six features were normalized entropy for each branch, top-two probability
margin for each branch, normalized Jensen–Shannon divergence and whether the
branches' top labels disagreed. Its seventh parameter was an intercept. There
was no hidden layer, class-specific rule, image identifier, correctness flag,
label-informed case selector or extra model.

All methods returned a full 102-class probability vector, not a hard choice
between two predicted labels. This matters because the original mixture can
occasionally be correct even when neither branch's first choice is correct.

## 2. How the comparison was controlled

### Data, initialization and assessment

- Inputs: selected `original-17`, `original-29` and `original-43` from the
  completed coverage comparison, selected epochs **19, 16 and 10** respectively.
- Population: the same **1,020 official validation photographs**, ten per class
  across 102 classes. All **6,149 protected test outcomes remained closed**.
- Recognition parameters, selected checkpoint identities, overview/crop
  configuration and original recorded labels stayed unchanged.
- Five deterministic class-stratified folds were shared across all seeds and
  methods: **816 fitting / 204 assessment photographs** per fold, with two
  assessment photographs per class.
- The historical 26 exact/candidate similarity links were used as grouping
  constraints, including transitive links. They connected no two validation
  photographs; all 1,020 validation components were singletons. This does not
  establish physical-subject independence beyond the available metadata.
- Within each class, IDs were ordered by SHA-256 of
  `flowers102-soft-fusion-v1|<decimal image_id>`, then assigned by rank modulo five.
  The fold manifest was saved and hashed before fitting.
- Each fitted condition saw the same 816 fitting labels. Assessment labels
  were absent from the fitting and prediction interfaces. Each photograph
  received exactly one out-of-fold prediction per condition and checkpoint.

The three checkpoints reuse the same photographs and folds. Their aggregate
counts describe **3,060 seed–photograph evaluations, not 3,060 independent photos**.

### Fixed objective and numerical implementation

For overview probabilities `p`, detail probabilities `q` and overview weight `w`:

`r = w p + (1 − w) q`.

F0 fixes `w=0.5`. F1 learns `w=sigmoid(a)`. F2 first applies a positive
temperature to each branch's logits, then learns one global weight. F3 uses
`w=sigmoid(b + beta·features)` with the six fixed features above; it does not
add the F2 temperature parameters.

The fitting objective was mean negative log likelihood (NLL) plus
`0.01 × sum(parameter²)`. Every fit started at zero, corresponding to equal
fusion and unit temperatures. Non-temperature parameters were bounded to
`[−4,4]`; log temperatures to `[−log(2),log(2)]`, giving temperatures `[0.5,2]`.

All fits used float64 and one zero-start L-BFGS-B optimization with analytic
gradients: maximum 500 iterations / 5,000 evaluations, `ftol=1e-12`,
`gtol=1e-8`. The implementation used a stable log-domain mixture without an
arbitrary probability floor. No penalty, feature, bound, fold, starting point
or solver was changed after seeing results. There were **no retries or sweeps**.

### Source checks and one actual release

Generated checks covered finite-difference gradients, equal initialization,
extreme logits, deterministic ties, full-probability mixing, fold isolation,
tamper rejection, complete queue accounting and process-group timeout behavior.
An initial generated failure in the failed-fit receipt path was fixed before
real fitting; the final affected suite passed **27 tests in 2.07 seconds**.
This was implementation verification, not evidence of model improvement.

The actual run was released once at **13:58:31 UTC / 21:58:31 Shanghai** on
15 October, using the existing NumPy 1.26.4 / SciPy 1.17.1 environment with at
most two numerical-library threads. The worker completed in **6.45 seconds**;
the independent supervising process recorded **6.76 seconds**, exit zero,
no timeout and absence of the owned worker process group. Its hard guard was
600 seconds. No GPU was started or contacted for this pilot.

| Fitted condition | Fits | Iterations per fit | Total objective evaluations | Time inside fitting calls |
| --- | ---: | ---: | ---: | ---: |
| F1 | 15 | 4 | 75 | 0.20 s |
| F2 | 15 | 9–13 | 175 | 0.53 s |
| F3 | 15 | 9–13 | 182 | 1.71 s |

These are small score-array fits, not neural-network training times or a hardware
benchmark. Input checks, prediction/export and other overhead explain the
remaining worker time.

## 3. Recognition outcomes: all conditions and seeds

Each fraction has denominator 1,020. Means average the three seed accuracies;
they do not select the best seed. Percentage-point changes are relative to F0.

| Condition | Seed 17: correct / accuracy | Seed 29: correct / accuracy | Seed 43: correct / accuracy | Mean accuracy | Mean change |
| --- | --- | --- | --- | ---: | ---: |
| F0 equal | 883 / 86.5686% | 902 / 88.4314% | 881 / 86.3725% | **87.1242%** | — |
| F1 global | 877 / 85.9804% | 891 / 87.3529% | 876 / 85.8824% | 86.4052% | −0.7190 pp |
| F2 temperatures + global | 879 / 86.1765% | 893 / 87.5490% | 883 / 86.5686% | 86.7647% | −0.3595 pp |
| F3 adaptive | 878 / 86.0784% | 891 / 87.3529% | 876 / 85.8824% | 86.4379% | −0.6863 pp |

The adaptive gate did not beat either the original method or the temperature
control in any seed. Against F1 it gained one correct record in seed 17 and
tied the correct totals in seeds 29 and 43; equal totals do not imply identical
predictions.

### Every paired comparison

“Corrected” means the reference method was wrong and the candidate was right;
“regressed” means the reference was right and the candidate was wrong. The net
is corrected minus regressed, computed using the same photograph IDs.

| Reference → candidate | Seed | Corrected | Regressed | Net correct | Accuracy change |
| --- | ---: | ---: | ---: | ---: | ---: |
| F0 → F1 | 17 | 12 | 18 | −6 | −0.5882 pp |
| F0 → F1 | 29 | 2 | 13 | −11 | −1.0784 pp |
| F0 → F1 | 43 | 9 | 14 | −5 | −0.4902 pp |
| F0 → F2 | 17 | 8 | 12 | −4 | −0.3922 pp |
| F0 → F2 | 29 | 3 | 12 | −9 | −0.8824 pp |
| F0 → F2 | 43 | 4 | 2 | +2 | +0.1961 pp |
| F0 → F3 | 17 | 12 | 17 | −5 | −0.4902 pp |
| F0 → F3 | 29 | 3 | 14 | −11 | −1.0784 pp |
| F0 → F3 | 43 | 9 | 14 | −5 | −0.4902 pp |
| F1 → F2 | 17 | 8 | 6 | +2 | +0.1961 pp |
| F1 → F2 | 29 | 8 | 6 | +2 | +0.1961 pp |
| F1 → F2 | 43 | 17 | 10 | +7 | +0.6863 pp |
| F1 → F3 | 17 | 1 | 0 | +1 | +0.0980 pp |
| F1 → F3 | 29 | 1 | 1 | 0 | 0.0000 pp |
| F1 → F3 | 43 | 2 | 2 | 0 | 0.0000 pp |
| F2 → F3 | 17 | 6 | 7 | −1 | −0.0980 pp |
| F2 → F3 | 29 | 6 | 8 | −2 | −0.1961 pp |
| F2 → F3 | 43 | 10 | 17 | −7 | −0.6863 pp |

Totals against F0 are F1 **23 corrected / 45 regressed**, F2 **15 / 26** and
F3 **24 / 45**. Thus this is not simply a method that changed nothing: it made
real corrections, but the additional harmful changes outweighed them.

## 4. Where the adaptive gate helped and harmed

The groups below were defined from **F0's** branch/final correctness after
prediction, solely for reporting. They were never gate inputs or sample weights.
Counts aggregate repeated seed evaluations of the same photographs.

| F0-defined group | Records | F1 corrected / regressed | F2 corrected / regressed | F3 corrected / regressed |
| --- | ---: | ---: | ---: | ---: |
| Both branches correct; final correct | 2,258 | 0 / 0 | 0 / 0 | 0 / 0 |
| Exactly one branch correct; final correct | 402 | 0 / 44 | 0 / 26 | 0 / 44 |
| Exactly one branch correct; final wrong | 112 | 23 / 0 | 14 / 0 | 24 / 0 |
| Both branch top labels wrong; final correct | 6 | 0 / 1 | 0 / 0 | 0 / 1 |
| Both branch top labels wrong; final wrong | 282 | 0 / 0 | 1 / 0 | 0 / 0 |

F3 recovered **24 of the 112** correct-branch/lost-final records, but lost **44
of the 402** existing one-correct-branch successes and one of the six successes
whose two branch top labels were wrong. It corrected none of the 282 joint
branch/final failures. This accounts for its entire net loss; it does not
diagnose why the underlying recognizer misclassified the images.

| F3 versus F0 | Seed 17 | Seed 29 | Seed 43 |
| --- | ---: | ---: | ---: |
| Correct-branch/lost-final records available | 46 | 30 | 36 |
| Recovered from that group | 12 | 3 | 9 |
| Lost one-correct-branch successes | 17 | 13 | 14 |
| Lost both-wrong-top successes | 0 | 1 | 0 |
| Net correct | −5 | −11 | −5 |

The mathematical agreement safeguard held: shared unique-top predictions
(784, 785 and 795 records by seed) were unchanged under every condition, with
zero violations. That safeguard protected agreement cases, **not the important
disagreement cases where most of the trade-off occurred**.

### Per-class effects

Each class contains ten assessment photographs, so one net changed answer is
ten class-recall percentage points. The table counts classes with positive,
negative or zero net change relative to F0. Macro recall equals accuracy because
the population is class-balanced.

| Condition | Seed | Classes improved | Classes worsened | Unchanged | Smallest / largest net answers per class |
| --- | ---: | ---: | ---: | ---: | ---: |
| F1 | 17 | 10 | 16 | 76 | −2 / +2 |
| F1 | 29 | 2 | 12 | 88 | −2 / +1 |
| F1 | 43 | 8 | 13 | 81 | −1 / +1 |
| F2 | 17 | 6 | 10 | 86 | −2 / +2 |
| F2 | 29 | 2 | 10 | 90 | −2 / +1 |
| F2 | 43 | 4 | 2 | 96 | −1 / +1 |
| F3 | 17 | 10 | 15 | 77 | −2 / +2 |
| F3 | 29 | 3 | 13 | 86 | −2 / +1 |
| F3 | 43 | 8 | 13 | 81 | −1 / +1 |

All 1,224 condition/seed/class count cells are retained in `summary.json`;
all 918 candidate-versus-F0 class changes are in `independent-readback.json`.
No class-specific tuning or favorable-class selection followed this analysis.

## 5. Probability quality is not the same as top-one accuracy

NLL measures the negative log probability assigned to the correct label.
The multiclass Brier score is the mean sum of squared differences between the
probability vector and the one-hot label. Lower is better for both metrics.

| Seed | Condition | NLL | Brier |
| --- | --- | ---: | ---: |
| 17 | F0 | 0.595199 | 0.200018 |
| 17 | F1 | 0.591179 | 0.198814 |
| 17 | F2 | 0.542483 | 0.198192 |
| 17 | F3 | 0.588725 | 0.197456 |
| 29 | F0 | 0.572155 | 0.195790 |
| 29 | F1 | 0.571496 | 0.195761 |
| 29 | F2 | 0.550632 | 0.199403 |
| 29 | F3 | 0.566473 | 0.192215 |
| 43 | F0 | 0.572697 | 0.213256 |
| 43 | F1 | 0.569978 | 0.212591 |
| 43 | F2 | 0.540108 | 0.211843 |
| 43 | F3 | 0.567518 | 0.210851 |
| Mean | F0 | 0.580017 | 0.203021 |
| Mean | F1 | 0.577551 | 0.202389 |
| Mean | F2 | 0.544407 | 0.203146 |
| Mean | F3 | 0.574239 | 0.200174 |

Fitting reduced out-of-fold NLL in every condition/seed. F3 also reduced Brier
score in every seed, while losing top-one accuracy in every seed. Those
objectives can improve by redistributing probability without preserving the
winning class at the decision boundary. The observed distinction does not prove
that a different loss would succeed, and it does not justify changing the
frozen success criterion after the fact. These probabilities are not validated
user-facing confidence percentages.

### What the fitted rules actually did

F1's overview weight ranged **0.5242–0.5894** across the 15 fitted folds. F2's
weight ranged **0.5265–0.5893**. F2 overview temperatures ranged **1.0840–1.6883**
and detail temperatures **0.8782–1.5037**; no coefficient reached its bound.

F3's out-of-fold overview weights varied by photograph:

| Seed | Minimum | 25th percentile | Median | 75th percentile | Maximum |
| --- | ---: | ---: | ---: | ---: | ---: |
| 17 | 0.5071 | 0.5799 | 0.6050 | 0.6175 | 0.6503 |
| 29 | 0.4380 | 0.5159 | 0.5307 | 0.5433 | 0.6596 |
| 43 | 0.4810 | 0.5555 | 0.6068 | 0.6098 | 0.6446 |

Its overview-entropy coefficient was negative in every fold; detail entropy
positive; overview margin positive; detail margin negative. The gate therefore
used the intended score-derived features, but that behavior did not distinguish
correctable disagreements from valuable existing fusions well enough. This is
a description of these fitted rules, not a causal proof or a safe confidence
rule. All exact parameter vectors, temperatures, objective histories and
per-photo weights remain available for inspection.

## 6. Verification, preservation and reproducibility

The separate readback script does **not** import the fitting worker or call an
optimizer. It reconstructs softmax distributions, gate features and mixtures
from the original saved logits and the retained fitted parameters; it then
recomputes metrics and corrections/regressions with independent set arithmetic.

Verified scope:

- Original source JSON sizes/hashes, checkpoint identities through receipts,
  source snapshot pins and pre-fit fold/release seals.
- All 45 fits: exact training/assessment membership, initial parameters,
  fixed settings, bounds, successful convergence and objective values.
- All **12,240 probability distributions** across four conditions and three
  seeds; maximum independent reconstruction error **1.78 × 10⁻¹⁵**.
- All 18 paired comparisons, five reporting-group partitions, 1,224 per-class
  count cells and the predeclared retain/advance decision.
- Baseline counts **883 / 902 / 881**, reproducing the original saved answers.
- Successful worker/supervisor exits and owned-group absence. No failed real
  fit or alternative release occurred.

The pilot is retained locally in
`outputs/flowers102/soft_fusion_20261015/`: **67 inventoried payload files /
13,930,249 raw bytes**, plus the inventory itself. It contains source/spec/test
snapshots, release and fold receipts, all fitted parameters and optimizer
histories, three compressed out-of-fold files, summary, logs and the independent
readback. This is new local numerical evidence, not a new remote backup or a
copy of public datasets/models. The earlier GPU backup is unchanged.

The frozen specification snapshot is 17,136 bytes, SHA-256
`0121d695c907b014f42902d96933c2334b8789b994784f9d7f0ad31d46ab606a`.
Main performed this verification using separate calculation code; this is
**not independent-person review** or an institutional approval.

Evidence links:

- [Approved protocol](FLOWERS102_SOFT_FUSION_PILOT_SPEC.md) and
  [implementation/execution record](FLOWERS102_SOFT_FUSION_IMPLEMENTATION.md).
- [Full metrics, class counts and all paired case IDs](../../outputs/flowers102/soft_fusion_20261015/summary.json).
- [Independent readback, exact fitted parameters and per-class changes](../../outputs/flowers102/soft_fusion_20261015/independent-readback.json).
- [Payload inventory](../../outputs/flowers102/soft_fusion_20261015/RESULT_INVENTORY.json)
  and [independent audit source](../../outputs/flowers102/soft_fusion_20261015/audit_saved_scores.py).
- [Release](../../outputs/flowers102/soft_fusion_20261015/release.json),
  [source inventory](../../outputs/flowers102/soft_fusion_20261015/source-inventory.json),
  [supervisor exit](../../outputs/flowers102/soft_fusion_20261015/supervisor-exit.json).
- [Seed 17 predictions](../../outputs/flowers102/soft_fusion_20261015/oof-17.json.gz),
  [seed 29 predictions](../../outputs/flowers102/soft_fusion_20261015/oof-29.json.gz),
  [seed 43 predictions](../../outputs/flowers102/soft_fusion_20261015/oof-43.json.gz).

## 7. Interpretation, limitations and next handoff

The frozen rule required F3 to beat F0, F1 and F2 **in every seed** before it
could merit a later confirmation proposal. It failed. Neither F1 nor F2 beat
F0 in all seeds, so the simpler-control fallback also failed. The recorded
decision is `RETAIN_F0_CLOSE_PILOT`.

This rejects **this specific bounded soft-fusion candidate**, not every possible
fusion method. It also does not show that Compact has no remaining improvement
potential. It establishes that the tested confidence/entropy-based gate made
more harmful changes than useful ones under the agreed fair comparison.

Key limits remain:

1. Fusion-level out-of-fold assessment does not undo prior validation exposure
   in checkpoint selection or proposal development. No final test claim follows.
2. The three seeds are repeated systems on the same photographs; they are not
   independent datasets. No inflated 3,060-photo confidence interval or
   significance claim is presented.
3. Historical similarity grouping is not exhaustive subject/session identity.
   The previously documented train–validation similarity candidate remains a
   limitation; the official split was not changed to improve the result.
4. This was one regularized, fixed gate family with NLL fitting. No hidden
   tuning was performed, and no claim is made about an untested alternative.
5. This is Flowers 102 research, not a tomato-disease deployment validation.

Adaptive gating and temperature calibration are not claimed as new algorithms.
The historical gating attribution and model-selection-bias sources remain in
the [frozen protocol's provenance section](FLOWERS102_SOFT_FUSION_PILOT_SPEC.md#8-provenance-prior-work-and-review-status).
The supplied proposal motivated the scope; Main implemented the approved
concrete protocol and reports the negative outcome without inventing a win.

Rubric contribution: controlled experimental design, technical implementation,
reproducibility, leakage-aware assessment and honest discussion of failure.
It is **not a demonstrated accuracy contribution or a finished-FYP claim**.

Files changed: isolated soft-fusion source/tests in the existing worktree,
the new local pilot output directory, this report, its implementation record
and additive project operation records. Original Compact, historical results,
dataset splits and the tomato demo were not edited. No commit/push was made.

Next handoff is human review of these findings. The fixed pilot is closed;
there is no automatic next experiment, model promotion, full-data gate fit,
protected-test release or GPU operation queued.
