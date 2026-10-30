# Challenge Extension Implementation Plan

> **For agentic workers:** Use superpowers:executing-plans inline; persistent
> owner review at stabilization, no temporary replacement agents.

**Goal:** Add meaningful cross-case and whole-study investigation without replacing
the accepted bench or pretending that unexecuted crops have predictions.

**Architecture:** Original root remains available. `/studio` imports the existing
bench and opens one extension dialog. Shared verified receipt cache supplies the
wall; a manifest-verified projection supplies the class lens. Pure calculation
and render modules stay separate from DOM ownership.

**Tech Stack:** Native ES modules, CSS, native dialog, Python standard library,
Node test runner, pytest, actual owned Ego browser.

## Global constraints

- Existing results only; zero model/training/provider/writes-to-service.
- Reuse canonical ZIP/assets;16MiB additional-write admission passed.
- Keep original demo, observations, source assets, PPT and user spaces intact.
- Class subsets exploratory; same-photo repeated fits not independent images.
- Exact source identity; no missing photos/predicted labels silently substituted.

### Task 1 — verified study projection and pure calculations

Files: `tools/serve_decision_playground.py`,
`tests/presentation/test_decision_playground.py`, new
`apps/decision-playground/study.mjs` and `study.test.mjs`.

- [x] Add failing tests for bounded `/studio` and `/study-lens.json` routes and
  source validation; run `python -m pytest tests/presentation/test_decision_playground.py`.
- [x] Add failing Node tests for cohort counts/macro recall, no-selection,
  per-seed differences, confusion destinations/remainder, exact changed-case
  selection and two-source wall outcomes. Run `node --test .../study.test.mjs`.
- [x] Implement projection and pure interfaces:
  `cohort(data, ids, seed)`, `confusions(data, classId, seed, limit)`,
  `changedCases(records, ids, seed, outcome)`, `wall(contexts, weight)`.
  Reject invalid IDs/seeds rather than silently widening scope.
- [x] Run generated and actual source arithmetic checks, including all102,
  passion flower, five lower classes and each fitted seed.

### Task 2 — additive image-led tools

Files: new `studio.html`, `studio.mjs`, `studio-render.mjs`, `studio.css`,
`studio-render.test.mjs`; minimal shared-cache exports in existing `app.mjs`.

- [x] Write failing render checks for distinct saved/what-if lanes, no fake test
  thumbnails, accessible class controls, negative outcomes and full-window shell.
- [x] Implement `/studio` importing existing bench, a shared exact-case loader,
  atomic paired wall, continuous balance and all-range leader rulers.
- [x] Add102-image class field, focused confusion paths, cohort controls and
  paged changed-case ledger; fixed complete-study anchor never takes subset values.
- [x] Implement maximum4 typed snapshots, immutable restore/export and preserved
  bench return. Local model/native execution remains impossible.
- [x] Implement linked selection, short purposeful transitions and reduced motion.

### Task 3 — actual operation, review and delivery

- [x] Start one new loopback listener; leave61428 and all old listeners alone.
- [x] Operate new preview in Ego36 alongside expert p1; full comparison flow,
  correction AND regression, class/seed/filter/empty, pins/export/restoration,
  keyboard/focus/reduced motion, unavailable/late states and readable sizes.
- [x] Independently recompute exported numeric values and source bindings.
- [x] Run focused Node/Python suite, whitespace and preservation checks.
- [x] One existing Presentation owner combined review; close actual findings with
  fresh proof without claiming a second review acceptance.
- [x] Record actual capability and remaining native-inference gap, not unmeasured
  10-minute completion. Update compact status/next/contribution/weekly/registry.
- [x] Finish Ego36 exactly once keeping only the useful new preview. No commit,
  push, PPT rewrite, old-demo deletion, bulk extraction or paid compute.

## Final handoff

All implementation/verification steps above completed. See
`docs/CHALLENGE_EXTENSION_20261030.md` for actual evidence and remaining human/
native-runtime boundaries. Ego36 finished exactly once, keeping only p2 at
`http://127.0.0.1:62906/studio`: all102 classes/all three fits, motion enabled,
two saved challenges and the expanded bench's capture3/weight0.51/observation
preserved underneath. Expert p1 and fixture p3 closed; no operation after finish.
Existing branch/worktree kept as-is, not merged or published.
