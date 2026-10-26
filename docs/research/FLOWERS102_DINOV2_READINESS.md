# Frozen DINOv2 Flowers recognizer — run-package readiness

## Completion addendum — 16 October 2026

This prepared package has now completed its authorized run on56122874. All
seven heads converge, selected validation1016/1020 (99.61%) versus strongest
Compact902/1020 (88.43%); actual audits/verified Macbackup/exactStop allpass.
See [completed findings](FLOWERS102_DINOV2_FINDINGS.md) and
[methods](FLOWERS102_DINOV2_METHODS.md). All preparation/pending language below
is preserved history, not permission to launch again. Test/demo/Stage2 unchanged.

16 October 2026, Shanghai. Preparation began15October; the artifact directory
keeps that original date. **Prepared and source-tested; not yet executed on GPU.**

## What is ready

The approved frozen generic DINOv2 ViT-B/14 recognizer is implemented as an
isolated module. It extracts one448-pixel final-LayerNorm CLS feature per image,
fits the declared seven L2-regularized linear classifiers on the1,020 training
photographs only, selects using the1,020 validation photographs, and compares
against every retained Compact seed, including strongest29 at88.4314%.

The package contains the exact official backbone, pinned author source/license,
existing train/validation bytes, retained original Compact checkpoints and
predictions, fixed numerical/native workers, guarded launcher, independent
result audit, preservation tools and JSON-only full Markdown exporter.
No protected test image or student-distillation experiment is included.

- [Portable kit](../../outputs/flowers102/dinov2_20261015/dinov2-stage1-kit-v1.tar.gz)
- [Exact operational run guide](../../outputs/flowers102/dinov2_20261015/package-v1/code/experiments/flowers102_dino/RUN_GUIDE.md)
- [Approved scientific specification](FLOWERS102_DINOV2_RECOGNIZER_SPEC.md)
- [Preparation verification receipt](../../outputs/flowers102/dinov2_20261015/preparation-readback.json)

## Verification actually performed

**55 generated/affected-regression tests passed in16.59seconds**, including39
new DINO tests. Explicit failing tests preceded implementation. Coverage includes
finite-difference gradients, unpenalized bias, deterministic train-only fitting,
validation-label exclusion from fitting, complete seven-setting selection and
tie rules, bounded numerical continuation, generated EXIF/preprocessing,
cache binding/tamper checks, once-only OOM batch fallback, exact comparator joins,
retained nested checkpoint schema, complete/failure journaling, generated full
result audit, deliberate output corruption and report limitations.

The archive was read back member by member: **2,089 payload files plus its
custody inventory,491,906,478 raw bytes; compressed440,718,790 bytes**.
Every payload count, size and SHA passed. The package inventory itself covers
2,088 files and491,557,477 raw bytes; its additional inventory file explains the
difference from archive payload counts. Exactly2,040 photos are included; all
6,149 protected test photos remain excluded.

Archive SHA-256:
`fd80acc11e116c85d27de156e4ed6c03eec5626df7a8d9b4c6f51d1d4f0825b0`

Package inventory SHA-256:
`579dbb1db2a40c1c94d918337f89e5fc9c7f5559ecb567727404b19de0bf4374`

Official B/14 weights:346,378,731 bytes, SHA-256
`0b8b82f85de91b424aded121c7e1dcc2b7bc6d0adeea651bf73a13307fad8c73`.
This is a locally computed full-byte identity of the official HTTPS download,
not a publisher-signed authenticity assertion. All14 retained author-source
files match the previous pinned revision. The three Compact checkpoints and
six associated result/prediction files also match historical custody hashes.
No model or real tensor was loaded on the Mac.

## Engineering decisions and honest history

The numerical implementation uses unconstrained L-BFGS-B (SciPy's limited-memory
L-BFGS implementation with no bounds), float64, exact declared objective and
convergence limits. The encoder is FP32/TF32-off. CPU preparation is synchronous,
within the allowed at-most-four-worker limit. An OOM can reduce batch16→8 once;
an iteration/evaluation limit can continue the same head once. Both are explicit
and recorded, not hidden native retries or scientific setting changes.

The first byte-package assembly found no physical `experiments/__init__.py`
because the repository uses a namespace package. A generated empty marker now
exists only in the portable package. The same unsealed assembly was completed;
no second model/data acquisition was needed. The combined test command initially
hit duplicate test-module basenames and was rerun with pytest's importlib mode.
No failed test was removed. Original Compact source and the tomato demo were not
modified.

During generated audit checks, corrupted summary/baseline claims initially
escaped validation. Regression tests exposed these; the audit now reconstructs
and checks those claims too. Integer/class counts are exact; independent scalar
metric arithmetic permits1e-12 rounding differences. That tolerance is not a
change to encoder outputs or a claimed bitwise native parity result.

## Remaining boundary before real results

The new authorization approves source/package preparation, not a paid launch.
No GPU was started, no SSH/provider operation occurred and no old rental window
was reused. Before execution Main still needs the current instance identity and
fresh explicit time/spending/Stop authority. Native runtime/checkpoint/CUDA
compatibility, actual throughput, accuracy, class gains/losses and latency/memory
are **unmeasured**, not inferred from generated tests.

The real run performs one finite2,040-image extraction, seven head fits and four
same-host recognizer timings. It retains all head settings and paired outcomes,
requires independent result audit, then copies unique output bytes off-instance
and verifies custody before the exact authorized Stop. Local report writing
does not require a running GPU. Fresh failure means preserve/diagnose, not an
automatic native relaunch.

## Scientific scope and handoff

This is a stronger-pretraining system candidate, not a new linear-classifier
algorithm or an architecture-only experiment. Validation selects both historical
Compact epochs and the new classifier regularization, with unequal disclosed
selection budgets. Existing duplicate and DINO pretraining-retrieval exposure
limits remain. Published Flowers scores are motivation, not expected gains.
Coverage and soft fusion remain closed. Distillation stays deferred until a
useful local teacher advantage is demonstrated and the next study is defined.

Rubric impact: competent baseline development, implementation depth, fair
reporting, reproducibility and attribution. Main completed a combined source/
specification self-review; no independent-person acceptance is claimed. A/B/C
remain on hold. All code is additive in the existing worktree; no commit/push,
merge, cleanup, demo promotion or final-test release occurred.

Next handoff: fresh authorized GPU connection/window, then the fixed run—not
another design cycle or new sweep.
