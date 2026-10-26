# Flowers 102: one frozen-branch soft-fusion pilot

15 October 2026 · Proposed protocol v1 for review · No fitting performed

## Decision and scope

**Preserve original full Compact and test only its probability-level combination.** Keep the trained encoder, overview head, pooled-crop detail pathway, ten input views, three retained checkpoints and all recognition parameters unchanged. Coverage remains closed. This is one small saved-score development experiment, not another representation-training campaign or a claimed new algorithm.

Question: **can a small automatic mixing rule correct more baseline errors than it creates, beyond simpler global calibration?** The proposal targets the observed correct-branch/lost-final pattern without claiming to solve all joint branch failures.

This document specifies the next experiment; it does not authorize or report execution. No CPU gate has been fitted, no model/image loaded, no test outcome opened and no GPU restarted. The next review is of this fixed protocol, not another descriptive audit.

## 1. Evidence and alternatives considered

The [saved-logit audit](FLOWERS102_COVERAGE_BRANCH_FINDINGS.md) found 112 correct-branch/lost-final records, 402 successes with exactly one correct branch, six successes with both branch top labels wrong, 282 joint failures and 2,258 all-correct records. These sum to 3,060 evaluations of the same 1,020 photographs across three seeds.

Three possible scopes were considered:

1. **Only fit a global weight:** simplest, but cannot answer whether per-image adaptation adds value. Retain it as a control.
2. **The four-condition saved-score pilot below — recommended:** tests one small gate against equal fusion, a fitted weight and temperature calibration, without additional image-model inference.
3. **Retrain recognition or stack a gate on calibrated branches:** larger or additional candidate families; excluded from this pilot. The existing evidence does not justify reopening representation changes.

The calculated “correct all 112 without any damage” scenario is not a target, prediction or attainable ceiling. No fitting uses the identities of those 112 cases.

## 2. Exact input contract

Use only `original-17`, `original-29` and `original-43` from the completed coverage run's retained `run1/run/` directory. Their selected epochs are 19, 16 and 10. They are the fresh matched A fits, not dense controls, seed ensembles, last-epoch substitutes or newly selected checkpoints.

For each of the three checkpoints, consume the existing 1,020 validation records containing image ID/hash, label, 102 overview logits, 102 detail logits and saved final probabilities. Preserve the original JSON and custody inventory. Verify source bytes against that inventory before a run. Checkpoint files remain unopened storage; their identities are checked using retained receipts.

Let `u` and `v` be the overview and detail logit vectors. Use stable float64 numerical calculations on saved values:

- `p = softmax(u)` and `q = softmax(v)`.
- Baseline `r0 = (p + q) / 2` must reconstruct the saved probabilities within the existing tolerance and reproduce **every saved final top label**. A mismatch is a terminal input failure, not a tolerance-adjustment opportunity.
- Predictions use deterministic first-index argmax for exact ties. All probabilities must be finite and normalized.
- Only the saved label is the fitting target; class IDs, filenames, image IDs, seed IDs, correctness flags and case-group labels are never gate features.

No new photographs, crop rendering, spatial-attention reconstruction, downloads or backbone forward passes are required. In particular, the retained predicted-class attention does not authorize analysis of unavailable rival-class spatial maps.

## 3. Four conditions, one fixed family

Here `sigmoid(a) = 1 / (1 + exp(-a))`. Every method returns a full 102-class probability distribution, never merely a chosen branch's top label.

| ID | Condition | Formula | Fitted parameters per checkpoint/fold |
| --- | --- | --- | ---: |
| F0 | Original equal fusion | `r = 0.5 p + 0.5 q` | 0 |
| F1 | Global weight | `r = sigmoid(a) p + (1-sigmoid(a)) q` | 1 |
| F2 | Temperatures + global weight | `r = sigmoid(a) softmax(u/T_o) + (1-sigmoid(a)) softmax(v/T_d)` | 3 |
| F3 | Small image-dependent gate | `r = sigmoid(b + beta·f(x)) p + (1-sigmoid(b + beta·f(x))) q` | 7 |

F2 has one global positive temperature per branch, not per class. Parameterize `T_o = exp(t_o)` and `T_d = exp(t_d)`.

F3 has six class-shared inputs and one intercept, with no hidden layer:

1. Overview entropy divided by `log(102)`.
2. Detail entropy divided by `log(102)`.
3. Overview top-one minus top-two probability margin.
4. Detail top-one minus top-two probability margin.
5. Jensen–Shannon divergence of `p` and `q`, divided by `log(2)`.
6. Whether their top labels disagree, encoded as zero or one.

All six features lie in `[0,1]`. No data-dependent scaling is needed. Entropy and margins are potential predictors, **not assumed correctness indicators**. Features use raw branch probabilities, not fitted temperatures; F3 is not an extra F2-plus-gate condition. No confidence threshold, hard router, class-specific offsets or additional feature subset is searched.

All parameters initialize at zero, so F1/F2/F3 begin at exactly equal fusion and F2 begins with temperatures one. Every fitted non-temperature parameter is bounded to `[-4,4]`; each log-temperature is bounded to `[-log(2), log(2)]`, giving temperatures `[0.5,2]`. These are proposed design choices fixed before the pilot, not values selected from its accuracy.

### Limited agreement safeguard

If both branches have the same unique top class `c`, then for any rival `j`, both `p_c-p_j` and `q_c-q_j` are positive. Thus any scalar convex mixture has

`r_c-r_j = w(p_c-p_j) + (1-w)(q_c-q_j) > 0`.

Positive temperature scaling also preserves each branch's unique top class. Therefore all four conditions preserve shared unique-top agreement in exact arithmetic. Test this property and report numerical/tie exceptions explicitly. It does **not** protect disagreement cases or guarantee improvement. Six existing correct final answers have neither branch's top label correct; probability-level mixing can preserve such behavior whereas hard top-label selection cannot.

## 4. Fitting and assessment boundaries

Use **one deterministic five-fold, class-stratified, photograph-grouped split**, shared by all methods and all three checkpoint seeds. Fit each checkpoint's fusion parameters separately; do not pool seeds to create extra apparent training photographs or an ensemble.

Group construction uses only the already-retained image hashes and duplicate/candidate-pair metadata. Take connected components of those historical links, conservatively treating candidate links as grouping constraints rather than confirmed duplicates; intersect components with the validation population. The current metadata contains 26 historical edges and produces **1,020 singleton validation components**—including transitive links through other IDs. No new image or test-outcome inspection is needed for this check. Physical-subject grouping beyond those recorded links is unknown.

For the current singleton groups, within each of the 102 classes sort image IDs by SHA-256 of UTF-8 `flowers102-soft-fusion-v1|<decimal image_id>`; assign sorted rank modulo five. Each fold then has two photographs per class: **204 assessment / 816 fitting**. The same photograph has the same fold under all seeds. Save and hash the fold manifest before any optimizer runs. If changed source metadata produces a multi-validation component, stop for a protocol amendment rather than silently splitting or discarding it.

For each seed and fold:

- F1/F2/F3 see exactly the same 816 fitting labels and scores.
- Optimize only on those fitting records; do not pass the 204 assessment labels to an optimizer, parameter-selection rule or early-stopping callback.
- Apply the fitted parameters once to the held-out fold's scores. Assemble one out-of-fold prediction per photograph and condition for each checkpoint.
- F0 uses the unchanged saved baseline on exactly the same assessment IDs.

There is **no hyperparameter selection, inner accuracy search, alternate fold split or best-seed selection**. Every optimizer setting below is fixed now. No post-pilot fit on all 1,020 records or deployable gate is included in this authorization scope.

Important limitation: the backbone checkpoints were already selected on the full validation population, and that population informed this proposal. These folds hold out labels from the **fusion fit only**, not from the complete system's development history. The result is exploratory out-of-fold evidence, not independent generalization or final test confirmation. The existing train–validation similarity candidate also remains a disclosed historical limitation; this pilot does not silently change official splits.

## 5. One bounded fitting procedure

For F1/F2/F3, minimize mean multiclass negative log likelihood plus `0.01 × sum(theta²)` over all fitted parameters. In F2, the temperature penalty acts on log-temperatures. The gate's zero-centered penalty shrinks coefficients toward the equal-fusion initialization. The strength is fixed, not swept; this experiment evaluates this particular regularized family.

Use one deterministic zero-start L-BFGS-B optimization per fit, float64, analytic gradients, maximum 500 iterations and 5,000 objective evaluations, `ftol=1e-12`, `gtol=1e-8`. A stable log-sum-exp mixture calculation avoids changing the objective with an arbitrary probability floor. Gradients must pass generated finite-difference checks before actual fitting.

This is **45 small numerical fits**: three fitted conditions × five folds × three existing checkpoints. F0 requires no fit. The same maximum optimizer budget and termination rules apply to every fitted condition; retain actual iterations, evaluations, convergence status, objective and elapsed time. These are not 45 backbone fits and are not claimed to have identical compute cost.

Execution is prospective CPU-only on saved numerical arrays, with a ten-minute total wall-clock guard and at most two numerical-library threads. Existing environment metadata reports NumPy 1.26.4 and SciPy 1.17.1; actual import/numerical checks remain implementation acceptance work. No dependency installation or GPU fallback is authorized.

A non-finite value, source mismatch, fold leakage, unsuccessful optimizer status, failed property check or elapsed-time limit terminates the pilot. Preserve completed/failed fit records honestly. Do not switch solvers, loosen tolerances, reinitialize, tune the penalty or rerun a failed fit automatically.

## 6. Outcomes and predeclared interpretation

Primary endpoint: **out-of-fold top-one accuracy difference from F0**, reported separately for seeds 17/29/43 and as their arithmetic mean. For every method pair, report corrections, regressions and their net, on the full 1,020-image population for each seed. Also report F3−F1 and F3−F2; beating F0 alone does not establish adaptive value.

Secondary reporting: per-class recall and changes, negative log likelihood, Brier score, fitted parameters, temperature/weight distributions, convergence and runtime. Macro recall equals accuracy on this balanced population. Do not present softmax or calibrated scores as validated user-facing confidence percentages.

Report corrections and regressions separately for these **F0-defined** groups, constructed only in the assessment/reporting stage:

1. Both branches correct, final correct.
2. Exactly one branch correct, final correct.
3. Exactly one branch correct, final wrong.
4. Both branch top labels wrong, final correct.
5. Both branch top labels wrong, final wrong.

Those groups are never used to select fitting records, weight training examples, build features or tune parameters. Preserve every assessment case ID, fold and full output distribution so net changes and harmful regressions can be audited.

Proposed advance/close rule, fixed before seeing results:

- **F3 merits a later confirmation proposal only if it has positive net accuracy change against F0, F1 and F2 in each of the three seeds.** Report per-class and protected-success losses even when that rule passes. This is a conservative development criterion, not a significance claim or automatic promotion.
- If a simpler fitted condition beats F0 in all three seeds but F3 does not meet that rule, prefer discussing the simpler condition; do not credit adaptation for its result. If both simple controls qualify, prefer higher mean accuracy, then fewer parameters on an exact tie.
- Otherwise retain F0. A mixed, null or harmful result closes this fixed gate pilot; do not add complexity or try another feature/weight sweep to rescue it.

The three seeds reuse the same photographs and folds. Do not calculate a binomial confidence interval pretending there are 3,060 independent photos or claim statistical significance from the seed mean. A passing exploratory criterion still needs a separately frozen final-confirmation protocol. All 6,149 test outcomes remain closed, with the previously documented overlap/sensitivity policy resolved before any later test release.

## 7. Implementation acceptance and deliverables

Before fitting, use generated score fixtures to test:

- exact equal-fusion initialization and reconstruction of the retained baseline;
- normalization, stable extreme-logit calculations, feature ranges and analytic gradients;
- unique-top agreement preservation, probability-level recovery of a class that is neither branch's top label, and deterministic ties;
- no dependence of fitted parameters on assessment-label changes;
- identical group folds across seeds/methods, group integrity and exact once-only out-of-fold coverage;
- tamper/NaN/missing-row rejection, timeout/failure preservation and no automatic retry;
- paired and five-group totals from an independent set-based calculation.

After approval, implement an isolated saved-score worker and generated tests; do not edit Compact or the demo. One proportional source verification precedes the single finite pilot. Retain source/recipe pins, fold manifest, parameters, optimizer histories, out-of-fold probabilities, paired case IDs, full-population/group/class metrics and any failure receipt. Provide a Markdown findings report distinguishing outcomes from speculation. No deployment or full-data refit follows automatically.

## 8. Provenance, prior work and review status

Local evidence: [branch audit](FLOWERS102_COVERAGE_BRANCH_FINDINGS.md), [completed experiment methods](FLOWERS102_COVERAGE_METHODS.md), [earlier branch analysis](FLOWERS102_PAIRED_BRANCH_FINDINGS.md), and [historical duplicate metadata](../../outputs/datasets/flowers102_official_20261015/duplicate-candidates.json). The prior fusion design discussion is reused and narrowed to this explicit four-condition proposal; earlier study results and sources remain unchanged.

The Initiator's attachment `4fba480e-1445-4598-9633-01c8a358f105` supplies the proposed direction and controls. The seven-parameter gate, fixed regularization/solver, five-fold schedule and advance rule are Main's proposed concrete choices for review—not empirically optimized settings or instructions attributed to the cited papers.

Adaptive gating is established prior work, not a novelty claim: Jacobs, Jordan, Nowlan and Hinton, *Adaptive Mixtures of Local Experts*, Neural Computation 3(1), 79–87 (1991), [author-hosted paper](https://www.cs.toronto.edu/~hinton/absps/jjnh91.pdf). This supports the historical attribution, not predicted LeafLab improvement.

Repeated selection on finite evaluation data can bias performance estimates: Cawley and Talbot, *On Over-fitting in Model Selection and Subsequent Selection Bias in Performance Evaluation*, JMLR 11, 2079–2107 (2010), [publisher page](https://www.jmlr.org/papers/v11/cawley10a.html). The exposure limitation applies here even with new fusion folds.

Main self-review: the four controls, parameter counts, fold arithmetic, shared-encoder preservation, class-shared inputs, assessment-label boundary, probability-level operation, failure limits and no-test/no-GPU scope are specified. Historical group metadata was checked without image execution; no candidate result is available. This is not independent-person approval. Existing owners remain on hold.

Rubric impact: fair experimental design, technical reasoning, reproducibility, attribution and leakage-aware interpretation. A useful new method or academic novelty is unproven. Changed files: this proposed specification and additive project status/decision/next-action/contribution/weekly/owner records. No source, checkpoint, data split or tomato-demo change.

Next handoff: review and approve this CPU-only saved-score pilot before implementation and fitting. The design skill's approval boundary is why this turn stops at a specification rather than silently running a new fitted method.
