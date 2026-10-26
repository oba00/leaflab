# Soft-fusion pilot implementation and execution

15 October 2026. Human “go ahead” approves the preceding fixed specification
and CPU-only fitting. Main only; existing owners hold. No GPU, model/image
loading, installs, test outcomes, demo edits, commits or pushes.

## Plan

Goal: execute the approved four-condition, five-fold, three-checkpoint study
once and report complete out-of-fold corrections/regressions.

Architecture: isolated `experiments/flowers102_soft_fusion/` in the existing
leaf-reference-preparation worktree; `core.py` owns score math and fitting,
`data.py` owns authenticated JSON/folds, `run.py` owns the finite queue and
metrics, `launch.py` owns the independent 600-second process-group guard.
Main repository holds outputs and findings; original trained sources stay intact.
Tech: existing Python, NumPy 1.26.4, SciPy 1.17.1, generated pytest fixtures.

Fixed constraints: F0 equal; F1 one weight; F2 two log temperatures + weight;
F3 six features + intercept. Ridge0.01; zero start; L-BFGS-B500iterations /
5000evaluations, ftol1e-12, gtol1e-8; weights' parameters[-4,4], logT±log2.
45fits, no retry; 204assessment/816fit per fold; max2numerical threads.

- [x] Generated RED tests for the exact core, folds and failure boundaries.
  Interfaces: `features(u,v)`, `predict(method,theta,u,v)`,
  `objective(theta,method,u,v,y)`, `fit(method,u,v,y)`.
  Finite differences check each gradient; zero parameters reproduce `(p+q)/2`;
  a three-class fixture preserves a correct mixture even with two wrong tops.
- [x] Implement the core and immutable JSON reader/grouped-fold joins.
  Fit gradient uses `w - responsibility_overview` for the mixing logit;
  log-temperature gradients use responsibility times `(z_y-E_p[z])`.
  Fitting receives training slices only. No metadata/correctness gate inputs.
- [x] Add queue/one-shot launcher and generated integration/failure tests.
  Each fit is written once; failed optimizer status stops without another call.
  Fresh output directory reserves the only run, source/fold pins precede fits.
  Parent terminates only its own new process group on timeout and records exit.
- [x] Run one proportional affected suite; self-review mathematical,
  leakage, provenance, scope and process boundaries. No independent-person
  review claim; no new owner wakes under Main-only direction.
- [x] Execute actual saved-score run once under guard; no fitted retry.
- [x] Independently reconcile JSON predictions, metrics and paired groups;
  write full findings and update project records. No full-data refit/promotion.

Source tests use generated fixtures only. Retained JSON input verification and
the actual 45fits are a distinct release after those checks pass. Any real-run
failure is preserved and reported instead of silently repaired and retried.

## Verification / execution log

Generated source verification: initial20intentional RED failures, then20passed;
seven additional integration/intake/failure checks exposed a duplicate-key bug
in the generated failed-fit receipt path. Fixed before real fitting; final
27passed in2.07s. AST/import scope checks passed. No historical suite replay,
real images/tensors, installation or native model work occurred. Main self-review
covers gradients, fold isolation, full probability preservation and one-shot
guard/failure paths; no independent-person review is claimed.

Actual release was authorized once under the independent600s guard. The approved
[specification](FLOWERS102_SOFT_FUSION_PILOT_SPEC.md) remains the scientific
contract; this record tracks execution without rewriting the original proposal.

Actual release15October13:58:31UTC:45/45fits converged, worker6.447s,
supervisor6.763s/exit0/no timeout/ownedgroupabsent. No retries. Independent
reconstruction of all12,240probability distributions differs by at most
1.78e-15; all18paired comparisons,1,224class cells, fold/source seals and
decision rule reconcile.67payloads/13,930,249rawB inventoried locally, plus
the inventory itself. No neural model, image, tensor or protected-test outcomes
were loaded; no GPU/provider action occurred.

Final mean accuracy F0/F1/F2/F3=87.1242/86.4052/86.7647/86.4379%.
F3 corrects24 and regresses45 repeated seed-photo records, losing to F0 in
everyseed. Neither simpler control qualifies. RETAIN_F0_CLOSE_PILOT; no
automatic retry/refit/tuning/promotion. [Full findings](FLOWERS102_SOFT_FUSION_FINDINGS.md).

Rubric: controlled design, numerical implementation, provenance and honest
negative-result discussion; no proven accuracy improvement/novelty claim.
Files: isolated package/tests in the existing worktree, inventoried local
outputs, findings and additive project records. Assumptions/limitations:
saved logits faithfully represent retained checkpoints; existing validation
exposure and incomplete subject grouping remain. Main self-review and separate
arithmetic readback are not independent-person approval. Next handoff: human
review; original Compact and demo unchanged, no GPU work queued.
