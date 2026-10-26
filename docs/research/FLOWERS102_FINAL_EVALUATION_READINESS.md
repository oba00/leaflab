# Flowers 102 final evaluation — package readiness

## Later execution outcome — 16 October 2026

The first authorized native attempt is now closed: twelve validation forward
files completed and all labels matched, but two internal scores failed the
fixed numerical gate. Protected test stayed closed; full custody passed and
56251240 is verified stopped. This does not alter the historical source/package
checks below. It does supersede a claim that native execution is ready to
continue without a compatibility/recovery decision.
[Findings](FLOWERS102_FINAL_EVALUATION_FINDINGS.md) ·
[Methods](FLOWERS102_FINAL_EVALUATION_METHODS.md).

16 October 2026 · Main Supervisor · `leaflab_flowers102_final_eval_v1`

## Outcome

**The evaluation package is built and verified for the next bounded GPU
validation-replay gate. The test set remains closed and execution is locked.**
No GPU was started, no provider/SSH action was taken, and no retained model or
real photograph was executed on the Mac. This is engineering readiness—not a
test result or proof that CUDA parity has already passed.

The Initiator explicitly authorized: “build and verify the evaluation package.
keep the test set closed and the gpu off.” Main implemented that scope. The
[original protocol](FLOWERS102_FINAL_EVALUATION_PROTOCOL.md) and its
[v1 lock](../../outputs/flowers102/final_evaluation_preparation_20261016/protocol-lock-v1.json)
remain byte-identical historical freezes. Their earlier “runner not implemented”
status describes protocol preparation; this later readiness record supersedes
that engineering status without altering the scientific rules or opening a gate.

## Deliverables

- [Portable evaluation archive](../../outputs/flowers102/final_evaluation_preparation_20261016/flowers102-final-evaluation-v1.tar.gz)
- [Detailed run guide](../../outputs/flowers102/final_evaluation_preparation_20261016/package-v1/code/experiments/flowers102_final_eval/RUN_GUIDE.md)
- [Package verification receipt](../../outputs/flowers102/final_evaluation_preparation_20261016/package-verification.json)
- [Complete payload inventory](../../outputs/flowers102/final_evaluation_preparation_20261016/package-v1/inventory.json)
- [Generated unit checks](../../outputs/flowers102/final_evaluation_preparation_20261016/generated-tests.json),
  [end-to-end integration](../../outputs/flowers102/final_evaluation_preparation_20261016/generated-integration.json),
  [portable-code check](../../outputs/flowers102/final_evaluation_preparation_20261016/portable-checks.json)

| Retained item | Verified quantity |
|---|---:|
| Original selected A/B/C/D checkpoints, three seeds each | 12 / 54,996,612 bytes |
| Saved validation prediction records | 12 complete files |
| Validation photographs, copied as opaque original bytes | 1,020 |
| Code/test/guide files | 22 |
| Total inventoried payload | 1,075 files / 221,541,490 bytes |
| Archive members including inventory | 1,076 files / 221,721,458 unpacked bytes |
| Compressed archive | 139,593,967 bytes, about 140 MB |
| Held-test images, held-test label rows, training image bytes | 0 / 0 / 0 |

The package also includes the original development manifest, pinned MobileNet
initializer, parent recipe/binding/custody references, unchanged inference model,
protocol and a deliberately disabled authority template. Training identities and
labels in the development manifest are retained solely for split disjointness;
their image bytes are not included. No teacher cache, optimizer state, full public
corpus archive or installed runtime is bundled.

Package inventory SHA256:

    9f90a935b7a8e24dcc73cdff45fd6be3e8500bb6e6a902ab223bf505474d690a

Compressed archive SHA256:

    6d9ca57d6b1841f257412054df92b1d1e4af3c8ecccffb23a18b454599859737

Every archive member was streamed back and compared with its original package
size and SHA. No unsafe paths, symlinks, missing members or extra files passed.

## What was implemented

The new `experiments.flowers102_final_eval` module is separate from the existing
training code. The parent model, preprocessing and train/validation split guard
were not edited. Implementation lives in the existing attached preparation
worktree; its complete runnable copy is sealed inside the archive.

1. **Frozen inputs and authority.** All twelve selected checkpoint byte identities
   and original selected epochs are mandatory. Wrong host, source, package,
   deadline, phase, checkpoint or manifest is refused. The shipped template has
   GPU/test authority disabled and no host or clock filled in.
2. **Native development replay.** Future remote-only code strictly reloads every
   selected state, verifies task/seed/condition/epoch/recipe/binding and the
   1,114,194-parameter architecture, freezes gradients, then compares all 1,020
   saved validation outputs per checkpoint. Exact argmax and the protocol's
   numerical tolerances are required; state digests must remain unchanged.
3. **Separate protected admission.** Only after an explicit test release and a
   successful same-host/package/window parity receipt may the future remote
   admission read original held-test/official-label records. It checks the
   original archive/MAT identities and official membership, then writes separate
   image-input and label-scoring manifests. This admission has not been run.
4. **Label-blind prediction.** The fixed twelve-checkpoint queue retains the
   original ten views, batch12, float32 and probability-mixture inference. The
   forward dataset has no label field. Files are durable per checkpoint, with
   image/checkpoint hashes, branch logits, probabilities and predictions. Progress
   contains counts—not interim test accuracy.
5. **Complete seal before scoring.** Missing, duplicate, reordered, modified or
   substituted outputs prevent the complete seal. Only then does the scorer open
   label rows, derive all three fixed populations and compute every seed/class
   metric and B−A/C−A/C−B/C−D contrast.
6. **Fixed uncertainty and audit.** The specified paired within-class exact-group
   bootstrap uses 20,000 repetitions, the fixed population RNG seeds and draw
   order, basic intervals, primary-family Bonferroni adjustment and separately
   labeled descriptive intervals. Literal count/recall reconstruction checks the
   saved metric reports; a second deterministic resampling pass checks the saved
   distributions and intervals.
7. **Bounded failure and preservation.** Separate one-shot phase claims, original
   absolute deadlines, GNU timeout with INT/KILL, process-birth/exit receipts,
   exposure journals and no automatic retry. The terminal preservation helper
   retains unique records and partial failures while excluding duplicate image,
   checkpoint and runtime payloads. Main still owns actual host admission,
   monitoring, verified off-instance custody and exact provider Stop.

## Verification actually performed

**46 distinct generated checks passed:** 45 focused tests plus one complete
all-class/all-arm integration. The 45 focused tests also passed when imported
from the sealed package rather than the working source tree.

The end-to-end fixture used **104 generated records covering all 102 classes**,
all twelve condition/seed positions, three generated sensitivity populations,
full 20,000-repetition distributions and a second complete audit replay. It is
not a sample of real Flowers test records and its output is not recognition
evidence. Smaller hand-checkable fixtures independently verified unequal class
support, macro versus micro denominators, paired corrections/regressions,
duplicate cluster sampling, draw order and interval arithmetic.

Generated image/tensor tests exercised view preprocessing, strict generated
state reload, frozen evaluation mode and the unchanged branch/fusion formula.
No retained checkpoint was deserialized. No real image was decoded. The final
verification process installed a read guard against the original held-test,
official MAT and full integrity-inventory paths; it recorded no protected read
attempt. All three native entry points refused execution on the Mac before
host/model/data access or output creation.

The final source check found no training calls or implicit acquisition imports
in the evaluator. Actual parent source hashes and completed scientific report
hashes still match their frozen values. No source guard was weakened to make
test access pass.

### Combined Main self-review and corrections

Test-first work and the final source review caught and corrected:

- An inventory rule that could otherwise overlook a nested file named
  `inventory.json`.
- Placement of the one-shot claim inside the sealed package; claims now live in
  a durable sibling directory so the worker's package check remains valid.
- Authority-file reserialization changing its byte identity; launch preserves
  the exact approved bytes.
- Missing early admission exposure journaling; failed metadata reads now retain
  an explicit conservative exposure record.
- A fixed full-study count in the generic audit receipt; counts now come from
  actual sealed coverage, while native admission still requires the frozen full
  population and queue.

The initial generated tests failed before these behaviors were implemented or
corrected. A temporary-path assertion was adjusted for macOS's canonical
`/private/var` path, and the standalone integration invocation was corrected to
use module discovery. Final recorded checks have zero errors, failures or skips.
No scientific rule, endpoint, checkpoint, tolerance or test sample was changed.

This is **Main's combined engineering/statistical self-review**, not an
independent person's acceptance. Existing A/B/C owners remain on hold; no
replacement agents or routine external messages were used.

## Remaining execution gates

1. Fresh explicit resource authority, exact host identity, original provider clock,
   bounded deadline and preservation destination.
2. Actual remote runtime admission and successful all-checkpoint validation
   parity. Generated CPU checks do not certify CUDA behavior or throughput.
3. Explicit protected-test release. Only then may the original held records be
   staged and their exact manifest identity admitted. No test identity was guessed
   or inspected during this preparation.
4. Complete test inference, scoring/audit, destination custody verification and
   an independently verified exact Stop. Markdown findings are written locally
   afterward, without keeping compute running for documentation.

The package is ready for those gates; **no GPU run or test opening is authorized
by this readiness file itself**. If a run is approved without test release,
perform validation parity only, then preserve and Stop rather than idle. Do not
restart an old stopped instance, silently repeat a failed phase or reset a clock.

## Scientific and academic limits

No final accuracy or improvement exists yet. A/B/C/D validation findings and their
unresolved C−D mechanism remain unchanged. Known duplicate relations, repeated
development exposure, unknown subjects and pretraining overlap remain disclosed.
Conditional bootstrap intervals are not proof of physical independence or
training-seed population effects. Ordinary distillation/view matching retain
their established-work attribution; implementation is not a novelty claim.

Affected rubric: controlled design, implementation depth, reproducibility,
critical discussion and attribution. Assumptions: retained official source and
checkpoint custody remain valid; actual native parity is still required.
Human authorship, understanding, submission and institutional approval are not
inferred from these AI-role artifacts.

Files added/updated: isolated evaluator/tests/run guide; sealed package/archive
and verification receipts; this readiness record; implementation plan/checkpoint
and compact project/current/next/contribution/weekly records. Previous reports,
protocol, model source, checkpoints and tomato demo are unchanged. The existing
worktree is retained; no commit, merge, push or external publication was made.
