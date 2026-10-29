# A-092 — Visible teaching selection combined review

28 October 2026 · `[Member C] — Evaluation and Reproducibility` → Main Supervisor.

## Disposition and readiness

**ACCEPT — Critical 0 / Important 0 / Minor 0.** No actionable implementation,
state, recovery, source-boundary or scientific-claim defect identified in this
bounded review. Ready for Main's actual-browser acceptance/handoff gate; this
does not independently certify rendered modal fit, native focus behavior,
human comprehension or scientific approval.

Explicit review root:
`/Users/virayatta/.codex/worktrees/team-demo-publish/vlm_vs_specialized_image_classification`.
Current changes are uncommitted work over the existing dirty A-091 surface, not
a fabricated commit-range diff. Existing scientific outcomes and prior user
work are not treated as new implementation.

## Source and interaction checks

- **A choice has a local visible destination.**
  [FlowersTeaching.tsx:91](/Users/virayatta/.codex/worktrees/team-demo-publish/vlm_vs_specialized_image_classification/apps/contact/src/light-table/FlowersTeaching.tsx:91)
  keeps the controlled recipe/view contract, with a separate `inspectView`
  action that selects the index and requests the viewer. The header opener,
  selected-input enlargement and main diagram controls point to the same dialog.
  Inside it, all ten choices update the selected capture, index, caption and
  recorded location together; they do not reopen the dialog or choose another
  source. The main illustration and enlarged inspection use the same admitted
  capture identity, not two purported teacher/student image results.
- **Native dialog lifecycle is explicit.**
  `FlowersTeaching.tsx:136–163` provides a labelled/described native dialog,
  an autofocus Return button, explicit Escape cancellation/close and ten
  roving choices. The wrapper's inspector lifecycle keeps open/closed state ephemeral, calls `showModal`,
  closes during cleanup and restores a still-connected originating control with
  `preventScroll`. Selection remains in the existing controlled store; modal
  openness is not inserted into schema-1 notes. Internal arrow/Home/End changes
  retain focus on the chosen tile. The final explicit Tab handler (`:136–140`)
  supplements native behavior: first/reverse and last/forward wrap to the other
  endpoint, including enabled recovery controls. It excludes disabled and
  `tabindex="-1"` buttons, so the selected roving tile, not one of the other nine,
  determines the ordinary endpoint. Reverse Tab from the retry heading targets
  the last control. SSR alone does not prove native browser focus behavior.
- **No background chapter action from the viewer.**
  [LightTable.tsx:50](/Users/virayatta/.codex/worktrees/team-demo-publish/vlm_vs_specialized_image_classification/apps/contact/src/light-table/LightTable.tsx:50)
  excludes key events from descendants of `dialog[open]`, alongside the existing
  form/notebook guards. Thus viewer keys do not intentionally activate chapter,
  replay or presenter shortcuts behind the modal. Native modal inertness is
  delegated to `showModal`, rather than imitated by a visual overlay alone.
- **Recovery retains exact evidence.** The dialog renders the last-admitted
  read-failure status, explicit missing-capture text and the existing same-source
  Retry when needed. It neither replaces failed pixels nor changes recipe/index
  to a different capture. The retry focus helper targets the dialog heading when
  the retry control owns focus; source timeout/abort/current guards and private
  retained admission remain unchanged. Healthy re-read remains in source details.
  The previously closed cached-interval warning/retry behavior is preserved.
- **Bounds are metadata, not a reconstructed original.** The viewer shows actual
  saved 224×224 student pixels and a recorded-coordinate rectangle within the
  admitted submitted-input dimensions. It explicitly denies a reconstructed
  original photo, saliency map, learned boundary or new prediction. Historical
  B/17 identity and recipe context remain visible. No teacher image, teacher
  probability, per-view score or crop truth is inferred by enlarging the input.
- **Scientific values and note compatibility remain fixed.** A/B still operates
  the symbolic 0/10 corresponding-guidance family, with global K→fused and H
  retained. It does not run a teacher/model or change the whole-study A/B means,
  interval, repeated counts, records or source pins. Existing result scope stays
  all 102 official-test classes / three fitted seeds / 6,149 photos, with repeated
  seed–photo gains/harms distinct from macro denominators. Observation selections
  remain recipe/index; the explicit B−A continuation and immutable earlier notes
  are unchanged. No measured outcome or scientific promotion is added.

## Verification and visual limit

Read the approved
`docs/superpowers/plans/2026-10-28-visible-teaching-selection.md`, current teaching
source/CSS, changed shell key guard and affected inspector/teaching/outcome tests.
The private reader and scientific adapters were reused, not re-audited through
real arrays, models, inference or experiment results.

Fresh reviewer command, from this checkout's `apps/contact`:

```sh
TSX_DISABLE_CACHE=1 node --import tsx --test \
  tests/teaching-inspector.test.tsx tests/flowers-teaching.test.tsx \
  tests/teaching-outcome.test.tsx
```

**18 passed, 0 failed**, reported duration 660.721166ms. The subset checks the
main→viewer callback, internal-only choices, every capture's exact URI/index/
bounds, close/cancel callbacks, missing-source display, private-session admission,
immutable source data, method/value invariance and interval-failure recovery.
Tests use the existing pinned display text through a fake fetch/SSR path; no
real network/model request or image decoding was performed. These are component
contract checks, not an executed native-dialog/browser rehearsal.

Within this same review Main found native Shift+Tab could reach browser chrome
(not the background application) and added the explicit first/last wrap above.
Main reports a focused RED→GREEN regression. I read the final handler and
independently ran only `tests/teaching-inspector.test.tsx`: **4 passed, 0 failed**,
461.008125ms, including forward/reverse wrapping, retry controls, heading focus
and ordinary native Tab advancement. The earlier 18-test run is not represented
as a fresh inclusive run after the addition; overlapping counts are not added.

Main reports a pre-Tab-addition full suite **955 passed**, then four inspector
tests/typecheck passing and the current manifest **10,482,653 bytes**, below the
unchanged 10 MiB cap. Those inclusive/type/build results are attributed, not
rerun by C; no post-addition inclusive total is inferred. No full suite or extra
broad verification was replayed.

Main owns the new browser space and screenshots. Main now reports all ten
distinct retained URIs and exact location changes, invariant study results,
diagram-to-viewer selection, Escape and explicit-close return in the browser.
Recovery/reduced-motion/flow and the final real Tab-cycle recheck remain with
Main. I did not operate a browser, view a new A-092 capture, or claim the
controls/image/location actually fit together at 1280×800. CSS establishes a bounded 1,000px-wide native viewer,
viewport-limited height, contained capture, pressed/focus states and reduced
motion, but cannot alone establish fit or obviousness. Main must inspect the
actual modal, all ten selections, focus trap/Return/Escape, no behind-dialog
shortcuts, failed capture/re-read, reduced motion and notebook restoration.
Earlier A-091 screenshots are not substituted for A-092 viewer evidence.

## Scope, provenance and handoff

Only **`docs/VISIBLE_TEACHING_SELECTION_REVIEW_20261028.md`** was created.
The 16 KiB report estimate passed
`python3 tools/storage_guard.py --preflight --incoming-bytes 16384` before the
write. No app/test/source edit, Git mutation, dependency installation, build,
asset copy, browser-space operation, provider/SSH/model/native/training action,
scientific audit or new/replacement agent was performed. The delivered expert
ZIP and unrelated dirty files were not changed.

Assumptions: the existing pinned retained reader, ten-capture admission and
completed-study adapters remain authoritative; only valid controlled indices
are produced by the supported controls. This review does not recover official
test photographs, teacher outputs or clinical reliability. Human presenter,
projector/native-zoom and assistive-technology acceptance remain separate.

Affected rubric: visible implementation response, demo/viva usability, faithful
method/results communication, source/state reproducibility and academic integrity.
No result/grade change, independent human/scientific approval or institutional
authority is implied. Self-review separated local selection from new inference,
ephemeral modal state from durable selections, symbolic guidance from actual
student pixels, and source/test correctness from pending rendered evidence.

Next: **Main Supervisor** completes the actual-browser/proportional final gate
and user-facing handoff, correcting any genuine rendered issue within this same
milestone. C is idle/frozen after this report; no further source work or new
review cycle is requested on the evidence currently available.
