# Decision Playground Implementation Plan

> Execute inline in the existing isolated worktree. Existing Presentation owner
> provides one bounded combined review after stabilization; no new subagents.

**Goal:** Build a distinct operable image/decision candidate for comparison with
the user's expert, without changing the current demo, PPT or scientific results.

**Architecture:** Small vanilla modules in `apps/decision-playground`, reading
byte-verified retained102-class receipts/assets from the existing ZIP through
one loopback-only read-only server. Pure score/geometry/state functions have
generated tests. Source only; no duplicated payload tree or dependencies.

**Tech Stack:** Browser HTML/CSS/ES modules/SVG, Node built-in test runner,
Python standard library; reuse the existing portable packet reader.

## Global constraints

- Existing research facts and checkpoint pins remain unchanged.
- Custom fusion is counterfactual arithmetic, not native or trained output.
- Actual ten crops do not have individual predictions or attention scores.
- Both retained correction and regression are offered, selections disclosed.
-16MiB additional storage admitted including small QA/export files, no assets.
- Desktop only per user preference; readable reflow, keyboard/reduced motion.
- No model load/run/training/GPU/provider/network acquisition/Git publication.

## Tasks

- [x] Create failing pure-model tests in `apps/decision-playground/lab.test.mjs`:
  mix102 normalization/endpoints, invalid vectors/weights, stable ties, true
  winner-region envelope, next turn/no-turn, exact nine-crop bounds and labelled
  source-bound exports. Run `node --test apps/decision-playground/lab.test.mjs`;
  expected failure: missing exported functions, then implement `lab.mjs` and
  rerun until green. Example: `mix([.8,.2],[.2,.8],.25)` must return `[.35,.65]`.
- [x] Add failing routing tests in `tests/presentation/test_decision_playground.py`
  for exact source whitelist, encoded traversal, external Host, write refusal,
  missing packet member and MIME. Implement `tools/serve_decision_playground.py`.
  Existing `Packet.read` remains the only asset-byte access; no runtime starts.
- [x] Implement `index.html`, `playground.css`, `render.mjs` and `app.mjs`:
  one permanent bench, two photo choices, actual capture geometry/fanout,
  continuous shared mix, both student outcomes,102-class competition, honest
  next-boundary jump, four observation slots, export and source panel. Reuse
  `loadTenViewReceipt` with exact SHA and async generation checks. Include
  native range controls, focus-preserving incremental updates and Escape.
- [x] Start one task-owned read-only server with the existing verified ZIP;
  browser-test pointer/keyboard, both cases, arbitrary mix/recorded reset,
  real turn/no-turn, exact tile selection, observations/export, retry/stale
  response, reduced motion and1440/1920/reflow layouts. Fix found issues with
  focused regression tests. Preserve user workspaces and existing listeners.
- [x] Request one combined source/render/scientific-boundary review from the
  registered Presentation owner. Main resolves actionable findings without a
  fabricated second ACCEPT or new scientific audit. Run one final proportional
  verification and archive only small useful QA, not a duplicate asset bundle.
- [x] Save final candidate/checks/limits, comparison criteria and a short operator
  route; update compact status/next/contribution/weekly/registry. Deliver the
  new separate URL. No claim of10–12-minute completeness or expert comparison
  before those are actually demonstrated; no commit/push in this request.

Self-review: each state comes from an explicit source or calculated scenario;
the old product is not overwritten. No blank instructions or hidden model work.

Final: [candidate and source/browser verification](../../DECISION_PLAYGROUND_20261030.md).
25 Node /35 Python final checks passed. Existing reviewer REVISE C0/I1/M1 on
its earlier snapshot; Main closed both findings with focused source/preview
decoding tests and actual browser fixtures, no invented second ACCEPT. Two
task-only development listeners were replaced as source routes changed; final
61428/PID17787 remains for user comparison. User app/PPT/ZIP/source bytes intact.
Source-only `photo.mjs`/`dock.css` were added to enforce admission and legibility;
there is no additional asset tree, dependency install or model execution.
