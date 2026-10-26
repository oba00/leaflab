# Adaptive saved-run workbench implementation plan

> For agentic workers: execute the assigned bounded tasks in the existing team;
> Main integrates and verifies the actual browser. User has already requested
> implementation without another approval/planning pause.

Goal: make the completed adaptive experiment inspectable, not merely a wall of
failed requirements. Keep Tomato default and the existing Flowers visual system.

Architecture: a self-contained React/CSS/SVG workbench consumes the existing
`AdaptiveStudy` and URL-owned `bench_mode`, `bench_metric`, `bench_seed`,
`bench_arm` selectors. It compares the same 60-epoch endpoints, not interpolated
training curves or equal-time results. Historical gates and their receipts remain
separate and unchanged. The raw-episode audit is read-only and does not silently
rewrite a scientific result.

Alternatives considered: another cosmetic frame pass does not meet the user's
need; a new training experiment has neither a diagnosed defect nor an approved
protocol. A saved-endpoint instrument adds useful interaction immediately without
new models, data, dependencies or compute rental.

## Implementation and verification

- [x] Member A audits raw measurement episodes and counts; Member C independently
  audits the frozen definition/implementation. Return concrete evidence, not an
  assumption that validating the completion register proves the experiment sound.
- [x] Member B owns `AdaptiveWorkbench.tsx`, `.css` and its test file. Use TDD:
  12 unique R/A/N/C × seed endpoints; independent accuracy/macro-recall; paired
  differences only against matching-seed Random; exact missing/duplicate/nonfinite
  refusal; committed selection distinct from preview; no fabricated trajectories,
  confidence intervals, success decisions or inference labels.
- [x] Main first adds failing selector/navigation tests: all four `bench_*` keys
  survive adaptive and adaptive-receipt routing, but are not admitted as unrelated
  fixed-study selectors. Existing bracket filters remain independent.
- [x] Main whitelists those keys, mounts `<AdaptiveWorkbench study={m.study}
  query={props.query} onChange={change}/>` before the unchanged four-gate section,
  and verifies integration plus the complete existing suite and production build.
- [x] Main tests actual clicks in a fresh browser workspace: metric/seed/method,
  absolute/paired display, keyboard, source detour/exact return, narrow layouts,
  reduced motion, normal Tomato and Flowers flow. Inspect the actual screenshot;
  do not substitute test counts for the visible outcome.
- [x] Review, storage guard and a new full-app
  preview. Preserve the user's existing workspace and saved work. Remove only
  owned fixture/build/dependency-link copies after verification.

Publication condition: use the existing authorized normal fast-forward Git
workflow, stage only the explicit source/test/Markdown files and verify remote
HEAD before reporting publication. Do not rewrite history or include artifacts.

Constraints: existing results only; no training/inference/model download/GPU or
provider actions; no new dependencies; no changed frozen thresholds or pooled
populations. Paired differences in this tool are descriptive endpoint arithmetic,
not new significance tests. Human/projector/full-platform acceptance remains open.
