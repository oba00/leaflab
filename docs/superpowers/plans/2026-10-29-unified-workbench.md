# Unified workbench implementation plan

> For agentic workers: use executing-plans task by task; project persistent-team
> routing overrides temporary replacement agents. The user has approved this
> integration. Do not stop for another design approval cycle.

**Goal:** Connect the retained desktop tools through one presentation workbench.
**Architecture:** Keep the existing vanilla presenter and PresenterSession; add a
small workspace controller and tools bar. Reuse the React evidence app in explicit
embedded mode. Serve both from one bounded local origin with canonical assets.
**Tech Stack:** Existing JS modules, React/TypeScript/Vite and Python local server.

## Global constraints

Tomato first; current Flowers theme. Existing results only. No training, model
downloads, GPU/provider actions, PPT edits, replacement owners or implicit runs.
Preserve original builds/browser work and all input/result/request bindings.
64 MiB additional source/build/QA storage admission passed before implementation.
No bulk asset copies or Git staging/publication in this milestone.

## Tasks

- [x] A: Serving composition. Inspect current runtime and source manifests;
  add only needed bounded support to serve the retained presenter assets and a
  fresh research build from one origin. Test GET routing, traversal/symlink refusal,
  MIME and no eager native load. Document an exact launch using canonical assets,
  preserved workspace/allowance if applicable. Main alone launches. Do not proxy
  arbitrary hosts or silently make native unavailable appear ready.
- [x] B: Explicit research embed. Own `apps/contact/src/workbench-embed.*`,
  minimal App integration, styles and focused tests. Query `workbench=1` is UI-only;
  emit `leaflab:evidence-ready` / `leaflab:evidence-route` and accept
  `leaflab:evidence-navigate` only from same-origin parent and a bounded `/...`
  route. Embedded DOM omits duplicate global shell, retains real content and exact
  internal navigation. Standalone unchanged. No model runs or browser actions.
- [x] Main: Presenter tools/state. Own `apps/presenter/workbench.mjs`, CSS,
  `app.js`, `index.html` and tests. Permanent Tomato/Flowers/Research with task tool
  memory, saved-only Background surface, full study index and retained hidden
  evidence frame. Returning restores the exact originating task/view/branch and
  control. Parent validates messages against its exact frame and origin.
- [x] Main: Test before implementation: assert tool switches never recreate the
  session, accepted evidence routes, exact context restoration, original routes
  preserved, ready/error evidence states and no automatic command submission.
  Run `node --test apps/presenter/tests/*.test.mjs` and focused React tests.
- [x] Main: Start one new bounded preview without touching user servers/tabs.
  Use one owned Ego workspace; operate full saved flow at1440×900 and1280×800.
  Inspect actual screenshots and network, not only code tests. Export a compact
  session record; prove no POST during saved navigation. Browser failure states,
  focus return and reduced motion must be checked.
- [x] Existing C: One proportional combined code/test/actual-QA review; Main
  closes findings with focused regression/browser checks, no broad scientific rerun.
- [x] Main: Record exact entry, capabilities, verification, remaining limitations
  and owners in the checkpoint/status/next/contribution/weekly/registry. Hand back
  only the useful result tab, leaving older demos and slides untouched.

The initial pre-change tests are the existing presenter suite. Each new contract
gets a failing regression before implementation. Keep changes focused; do not
refactor scientific data or duplicate large app/assets to simplify integration.
