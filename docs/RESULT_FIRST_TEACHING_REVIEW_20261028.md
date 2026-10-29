# A-091 — Result-first teaching combined review

28 October 2026 · `[Member C] — Evaluation and Reproducibility` → Main Supervisor.

## Outcome and readiness

**ACCEPT — Critical 0 / Important 0 / Minor 0 outstanding.** The result-first
composition improves presenter clarity and preserves the scientific result.
Main implemented the sole prior Important finding I1; its narrow source/test
closeout below passes. Readiness: **accepted for this bounded combined review**,
not a claim that Main's final operational gates or human presentation approval
are complete. No new scientific work, source migration, replacement owner or
broad review cycle is recommended.

Explicit review root:
`/Users/virayatta/.codex/worktrees/team-demo-publish/vlm_vs_specialized_image_classification`.
This is the current uncommitted repair over the existing dirty A-090 worktree,
not a fabricated commit-range diff or a review of the canonical checkout.

## Findings and same-review closeout

### Critical

None identified in this bounded review.

### Important

None outstanding. **Closed I1 — Cached interval masked failure of the latest
interval-source read.** Its original Important severity and reproduction are
retained below as historical review evidence, not a current blocker.

Location:
[FlowersTeaching.tsx:25](/Users/virayatta/.codex/worktrees/team-demo-publish/vlm_vs_specialized_image_classification/apps/contact/src/light-table/FlowersTeaching.tsx:25)
and the summary failure handler at
[FlowersTeaching.tsx:196](/Users/virayatta/.codex/worktrees/team-demo-publish/vlm_vs_specialized_image_classification/apps/contact/src/light-table/FlowersTeaching.tsx:196).

At initial review, the failure handler retained an existing `effect` while
setting `summaryError:true`. The outcome renderer tested `effect` first and
printed the ordinary 98.75% interval without disclosing the failed re-read.
The image-read status was independent; a successful image read left no other
warning. This was a reachable same-source Retry path, not an invalid forged
result or a request to discard prior evidence.

Initial public controlled-view probe, using a generated prior effect and no
source/image/model request:

```ts
const effect = {point:4.4, low:3.68, high:5.10, confidence:.9875,
  corrections:1182, regressions:417,
  source:{path:'generated-prior-authenticated-interval.json', bytes:1,
          sha256:'0'.repeat(64)}};
// renderToStaticMarkup(FlowersTeachingBody({...ordinaryControlledProps,
//   effect, summaryError:true}))
```

Initially observed, before the correction:

```text
Old interval remains displayed: true
Visible stale/error disclosure: false
Page status warning: false
```

Impact: the presenter cannot distinguish a currently successful source read
from continued display of a prior authenticated interval after a failed read.
The interval need not be numerically wrong for this to violate the plan's honest
failure contract. The initial three passing tests covered only
`summaryError:true` with no cached effect and missed this branch.

Requested correction: keep the last valid interval if desired, but visibly state
that the latest same-source read failed and identify the interval as previously
authenticated; alternatively clear it and show unavailable. Keep fixed completed
endpoints/counts and the retained-input state independent. Expose the existing
same-source retry without introducing a fallback interval or recomputation.
Add a cached-effect + failed-re-read regression alongside initial failure,
successful load and subsequent successful recovery. No coefficient, metric,
confidence level or source pin changes are needed.

**Closure verification:**
[FlowersTeaching.tsx:26](/Users/virayatta/.codex/worktrees/team-demo-publish/vlm_vs_specialized_image_classification/apps/contact/src/light-table/FlowersTeaching.tsx:26)
now renders a visible `role="status"` notice whenever the interval read fails.
With a cached effect it says the previously verified interval is being shown;
without one it says unavailable/no substitute. “Re-read saved source” calls the
existing retry path after its focus handoff; the parent passes that callback
through to the outcome panel. A successful summary load still replaces the
state with `{effect}`, clearing the error. Fixed metrics and input admission are
unchanged.

Main reports the added regression RED (**3 passed / 1 failed**) before this fix,
then GREEN. I independently reran the four focused tests and a generated
controlled-view probe: cached warning present; initial failure has no substitute;
retry callback called exactly once; recovered state removes the warning; the
retained effect object is unchanged. This closes I1 within the same review.

### Minor

None requested. The earlier vertical composition is superseded by Main's
side-by-side correction and refreshed captures reviewed below; its fold problem
is not carried forward as an outstanding finding.

## What is sound

- **Metric and population boundaries:** `FlowersTeaching.tsx:13–29` obtains the
  A/B means and B−A delta through unchanged `flowersStudy('b-a')`. Both endpoints
  stay visible, the unit is mean macro recall over all 102 classes/three fitted
  seeds on 6,149 official-test photos, and differences are percentage points.
  Counts 1,182 corrections / 417 regressions are explicitly repeated seed–photo
  outcomes (18,447), not unique photos or the macro-recall denominator. Rounded
  endpoint/delta values are independently derived, not recomputed from print.
- **No switch-created scientific outcome:** A/B and capture selection do not
  change the completed outcome panel. Both A and B are shown simultaneously;
  fixed 0–100% bars are not learning progress or this image's score. The talk
  track distinguishes a completed recipe comparison from operation of a symbolic
  diagram and directs attention to gains, losses and the control. The source
  details retain fitted-seed/uncertainty and no-generalization qualifications.
- **Method and illustration:** one Historical B/17 student capture remains
  separate from official-test results. Global K → fused answer and retained H
  are kept in both modes; B's ten indexed corresponding-view connections include
  view 0, with V averaged across ten logits at temperature 4. There is no teacher
  photo duplicate, fabricated teacher score, per-view prediction or weight swap.
  Source/reader authority remains the private pinned retained path; no new tree
  or user's live session is introduced.
- **Observation/export provenance:** `FlowersTeaching.tsx:90–93` now records the
  fixed study finding with its class-count source path/SHA and separately binds
  the historical illustration path/SHA/request/capture. Its detail correctly
  names all-class/three-seed/test scope and repeated-count limitations. The note
  does not quote an unpinned numeric CI. Existing notes and schema-1 selections
  are not migrated or rewritten. Main's unchanged explicit continuation helper
  still selects B−A while retaining valid class/display context and removing an
  incompatible contrast pin; ordinary Compare navigation remains independent.
- **Controlled/failure/accessibility behavior:** the input reader retains its
  timeout/abort/current guards and last-valid recovery. Selected input, bounds,
  view picker, filmstrip and guidance buttons share the controlled index.
  Invalid selections remain unavailable. Buttons/selects/details retain labels,
  focus styles and keyboard control; finite emphasis has cleanup/reduced-motion
  guards and no queued source-arrival replay. I1 concerns the new, separate
  interval read, not a weakening of the existing input reader.

## Actual visual inspection

I viewed both provided local screenshots, without operating a browser:

- `/Users/virayatta/Library/Application Support/LeafLab-ResultFirst-20261028/qa/final-a1440.png`
- `/Users/virayatta/Library/Application Support/LeafLab-ResultFirst-20261028/qa/final-b1280.png`

These are the refreshed side-by-side captures, not the earlier vertical build.
The result story and its action occupy the left column, beside the operated
method and one historical input. In both, the question, simultaneous A/B numbers,
B−A difference/interval, gains/harms, evaluation scope, “Inspect the gains and
losses” action, full historical-input card and all ten student symbols are
visible before the fixed footer. B's ten target/edge connections are visible
together; A retains ten student symbols without that family. No horizontal
clipping is apparent. The completed panel remains the same in A and B. This
gives the presenter a concrete finding, visible method difference and action,
rather than merely relabelling the earlier duplicate photos.

Main's corresponding 1280×800 layout measurements are attributed: result bottom
607.86px, CTA bottom 669.86px, ten-row/edge family bottom 589.08px and workspace
bottom 707.5px, with no horizontal overflow. I independently viewed both PNGs,
but did not operate scroll, keyboard, recovery, export or reduced-motion in the
real browser, nor inspect physical projection/native zoom or assistive
technology. Screenshot inspection establishes these displayed states, not all
interaction states or human comprehension/approval.

## Verification, attribution and boundaries

Read the approved A-091 plan, current teaching source/CSS, LightTable callbacks,
the two affected teaching tests and the narrow unchanged class-source declaration.
No scientific outcome was recomputed or reopened. Main's first full-suite
**951**, typecheck/build pass is attributed; it preceded the browser layout
correction, so it is not claimed as an independently rerun final gate here.
Main reports the current corrected 16-asset build as **10,477,649 bytes**, within
the unchanged 10 MiB cap. No new inclusive result is inferred from that build.

Fresh proportional reviewer command from this checkout's `apps/contact`:

```sh
TSX_DISABLE_CACHE=1 node --import tsx --test tests/teaching-outcome.test.tsx
```

**4 passed, 0 failed**, reported duration 336.034542ms on the I1 correction.
The earlier three-test run (326.795958ms) and original failing-behavior probe are
historical. The narrow closure probe additionally verified the warning/retry /
recovery behavior described above. Both probes used generated metadata, made no
network/source/image/model call, created no fixture/result file and ran no
bootstrap. Focused counts overlap Main's suite and are not added into another
total.

Main also reports **19 connected actual-browser checks**: Tomato reveal, teaching
keyboard/input recovery, explicit B−A continuation, losing class 2 (4 corrections /
9 regressions), zero-net class 20 (1/1), unresolved C−D, exact teaching return and
notebook export/refresh. These are attributed, not independently rerun. Main's
interval-specific browser failure and motion checks are still being finished;
this ACCEPT does not mark those gates complete or invent a final inclusive count.

Only **`docs/RESULT_FIRST_TEACHING_REVIEW_20261028.md`** was created. The honest
16 KiB estimate passed
`python3 tools/storage_guard.py --preflight --incoming-bytes 16384` before this
write. No implementation/test edit, Git mutation, build/browser operation,
provider/SSH/model/native/training/inference, asset copy, new agent or modification
of the delivered expert ZIP occurred. PNGs were viewed in place, not copied or
treated as new scientific image evidence.

Affected rubric: faithful result/method explanation, demo/viva usability,
implementation coherence, evaluation/source reproducibility and academic
integrity. No performance promotion, grade, clinical reliability or institutional
authority is implied. Assumptions: existing completed-study/class-count and
private retained-source adapters remain the approved authorities. Biological
independence, new-population generalization, official-test photograph recovery
and numerical teacher outputs are not supplied by this page.

Self-review: distinguished repeated counts from macro denominators, fixed study
results from a historical picture, source pins from current read success, and
source/screenshot acceptance from human presentation approval. Requested and
closed only the concrete cached-interval failure correction; no new scientific
or broad review workflow is proposed. Main authored the implementation fix; C
only updated this review after the bounded verification.

Next: **Main Supervisor** completes its remaining final integrated/browser
evidence and user-facing handoff; I1 is closed. No
direct Initiator contact or independent human/scientific approval is claimed.
