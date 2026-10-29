# A-090 — Teaching connections combined review

28 October 2026 · `[Member C] — Evaluation and Reproducibility` → Main Supervisor.

## Outcome

**ACCEPT — Critical 0 / Important 0 / Minor 0.** No actionable source, method,
state-compatibility or evidence-boundary defect remains in the final candidate
reported frozen by Main. This verdict includes the corrected layout evidence,
not merely labels and source-test assertions. It is a bounded internal review,
not human/scientific/institutional approval or completion of Main's remaining
operational and Presentation checks.

Explicit review root:
`/Users/virayatta/.codex/worktrees/team-demo-publish/vlm_vs_specialized_image_classification`.
No canonical-checkout implementation was reviewed or changed instead. A-089's
earlier source review is historical: it did not establish user acceptance of
the rejected duplicate-picture composition and is not reused as that evidence.

## Source, method and state findings

No Critical, Important or Minor correction is requested in this review.

1. **The illustration now shows the actual recipe difference.**
   [FlowersTeaching.tsx:33](/Users/virayatta/.codex/worktrees/team-demo-publish/vlm_vs_specialized_image_classification/apps/contact/src/light-table/FlowersTeaching.tsx:33)
   keeps global teacher target → final fused answer in both A/B. Both retain H;
   the final shared note explicitly separates retained supervised learning from
   K's fused destination. A has no individual-view teacher targets but keeps all
   ten student-output symbols. B adds indexed target j → output j edges for every
   j=0…9, including overview 0; selection highlights a member of that family,
   rather than creating only one target. Target count 0/10 is a structural method
   count, not a measured score or teacher-distribution diversity claim.
2. **Loss/fusion statements match the bounded method record.**
   `FlowersTeaching.tsx:125–130` preserves A=`.75 H + .25 K(global→fused)` and
   B=A+`.25 V`, without renormalizing G or implying ten unaveraged .25 additions.
   V is averaged over ten individual-view logits at temperature 4. H averages
   overview/pooled-detail branch cross-entropies, not fused-answer CE. Final
   fusion averages overview and pooled-detail probabilities, not ten teacher
   votes. The vision-only DINOv2/classifier teacher is not called a VLM; the
   historical global center-crop target is distinguished from aligned view 0.
3. **One authentic selected input; no teacher-photo substitute or invented output.**
   `FlowersTeaching.tsx:98–109` renders one large student capture; thumbnails
   remain actual retained student inputs. The visible caption now identifies
   Historical B/17, not merely a closed source disclosure. Bounds/index/input
   identity remain tied to the selected admitted view. Symbols/arrows are labelled
   loss guidance, with no numeric teacher targets, per-view predictions, saliency,
   calibrated confidence or simulated learning. A/B switching changes the diagram,
   not those pixels, a checkpoint or a selected-picture performance result.
4. **Private read authority and recovery are unchanged.**
   `teaching-data.ts:17–33` still creates a private `LiveSession` with a throwing
   live API and invokes only existing pinned `openRetainedExample('flowers', ...)`.
   The unchanged reader/pin path retains exact size/hash admission before retained
   result admission, GET/same-origin reads, timeout/abort and late-update guards.
   It never uses a user's live session. Failure keeps the last admitted identity,
   exposes same-source Retry and does not select another photo. Historical raw
   producer origin is not rewritten into a fabricated new scientific origin.
5. **Controlled selections and observations remain compatible.**
   TeachingSelection stays `{recipe:'A'|'B', viewIndex:0…9}`, default A/5;
   picker, diagram and filmstrip share the same controlled index. All ten indices
   and keyboard endpoints remain available. Invalid held selections refuse
   rather than borrow a view. New notes describe symbolic guidance and bind the
   admitted source/request/capture; existing schema-1 notes retain their text and
   restore the same recipe/index without a migration or destructive rewrite.
6. **The explicit result action now opens its promised B−A comparison.**
   [LightTable.tsx:19](/Users/virayatta/.codex/worktrees/team-demo-publish/vlm_vs_specialized_image_classification/apps/contact/src/light-table/LightTable.tsx:19)
   is a pure selection helper. For valid held context it sets `b-a`, keeps
   class/order/scrub, preserves an already-B−A record pin and removes another
   contrast's pin. Both explicit Continue callbacks use it (`:39`, `:69–71`).
   Ordinary Compare navigation still resumes independently; prior observations
   are not modified. The diagram itself emits no measured A/B number. Existing
   comparison adapters retain four recipes, 102 classes, three seeds, losses,
   zero-net trades and unresolved C−D; no result promotion or pooling is added.
7. **Motion remains honest, finite and cancellable.**
   `FlowersTeaching.tsx:137–168` emphasizes guidance/selection, not measured
   numbers or training progress. Effects are finite and cleanup-cancelled;
   reduced/hidden-at-start modes skip them. The intent helper records actions
   even before data readiness so asynchronous source arrival does not replay a
   queued action. The existing comparison's scientific values and motion/state
   contracts are not changed by this repair.

## Corrected-render and verification evidence

The initial visual failure was material and was not accepted: the filmstrip
hid the graph below the opening, and the selected image exceeded its inner plane.
The final source places the input/graph workspace before the filmstrip; explicit
grid tracks and image min/max bounds address the intrinsic-height overflow.
The final compact K/arrow and 76px target-count column preserve text while
reducing unnecessary vertical expansion (`teaching.css:35–36`, `:50–59`).

I read Main's final **layout metadata**, not the PNG pixels:
`/Users/virayatta/Library/Application Support/LeafLab-TeachingConnections-20261028/qa/layout-final.json`.
Its four cases are A/B × 1440×900 and 1280×800. Each records one large photo,
all rows initially visible, no horizontal overflow and photo/inner heights both
242px. A records zero per-view targets/edges; B ten. Grid bottom is 700.5390625px,
within the recorded main bottoms of 809px / 709px. These observed layout records
address the reported failure; they are not an inference from labels or CSS alone.

Main reports the corresponding `final-{A,B}-{1440,1280}.png` captures in that
same `qa/` directory and personally inspecting A/1440 and B/1280. The previously
reported 23 actual-browser functional checks cover all ten input links, stable
pixels/global guidance across A/B, no switch-triggered requests, keyboard use,
explicit B−A continuation from C−D and unchanged old notes. These browser/pixel
observations are **Main-supplied**, not independently repeated by C. Presentation
review of explanatory usefulness remains separate; C has not operated a browser
or certified physical projection/human comprehension.

Fresh reviewer spot check, from this checkout's `apps/contact`:

```sh
TSX_DISABLE_CACHE=1 node --import tsx --test \
  tests/light-table-shell.test.ts tests/light-table-state.test.ts \
  tests/light-table-navigation.test.ts
```

**15 passed, 0 failed**, reported duration 301.220208ms. This metadata-only
check covers the pure helper, schema/immutable notes, exact restoration, routes
and independent navigation. It ran before Main's final copy/layout-only deltas;
I subsequently inspected their final source and matching assertions, without
replaying a full suite or loading retained picture payloads.

Main's final frozen-source gate is attributed: **948/948 inclusive tests**
(4271.44875ms), typecheck/build passing, **16 assets / 10,470,315 bytes** within
the unchanged 10 MiB static cap. The earlier 946 baseline, focused owner results
and C's 15 overlap these checks; they are not added into another total. Main
states motion/recovery/export and final served-asset/runtime probes are still
being finished. This review does **not** mark those operational gates complete.

## Provenance, scope, limitations and handoff

Sources: the approved A-090 design/plan; B's
`docs/TEACHING_CONNECTIONS_METHOD_20261028.md`; current QA record and final Main
freeze/layout/test facts; current teaching source/CSS/tests, LightTable helper /
callbacks and narrow unchanged private-reader/state dependencies. Method units
were checked against the existing textual method authority, not a new native
loss, target-cache or experiment reconstruction. The latest negative F−C and
other control/adaptive science remain separate; none was reopened or changed.

Only **`docs/TEACHING_CONNECTIONS_REVIEW_20261028.md`** was created.
The 16 KiB estimate passed
`python3 tools/storage_guard.py --preflight --incoming-bytes 16384` before this
write. No implementation/test edit, direct Git command/mutation, asset/source-tree
copy, new agent, browser/build, scientific audit, model/image payload loading,
native/inference/training, provider or SSH operation was performed by C.
Reading the named layout JSON did not load its referenced images.

Assumptions/limits: existing retained admission and completed-study authority
remain accepted sources. Native scientific correctness, crop-teacher reliability,
pairing mechanism, biological independence and new generalization are not
established by the diagram. Official-test photos and actual teacher pictures /
numeric targets are not recovered or invented. B's historical input is not a
paired A/B image-level result. Final operational checks, Presentation review,
native zoom/projector, assistive-technology and human rehearsal remain outside
this bounded acceptance.

Affected rubric: faithful method explanation, implementation coherence,
state/source reproducibility, demo/viva usability and academic integrity.
No new empirical improvement, score/grade, result promotion or institutional
authority is claimed. Self-review separated H from fused K, global from indexed
view guidance, symbolic targets from actual pixels, valid result-link context
from immutable old notes, and supplied corrected renders from C's source checks.

Next: **Main Supervisor** combines this ACCEPT with Presentation's capture
review and the remaining operational evidence, handles any actual render
finding, and makes the user-facing handoff. No direct Initiator contact,
independent human/scientific approval or further experiment is implied.
