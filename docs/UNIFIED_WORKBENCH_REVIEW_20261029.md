# Unified desktop workbench — combined Member C review

Date: 29 October 2026. Owner: [Member C] — Evaluation and Reproducibility.

Outcome: **ACCEPT — Critical 0 / Important 0 / Minor 0** for the bounded internal engineering review and closure of its two recorded findings. Both fixes passed the narrow final verification below. Main's final preview restart/visual check remains separate; this is not external, scientific, institutional or human approval. The review is now frozen; no broader audit was reopened.

## Scope and evidence authority

Reviewed the approved unified-workbench design and plan, the current QA checkpoint, and the actual files in `/Users/virayatta/.codex/worktrees/team-demo-publish/vlm_vs_specialized_image_classification`: presenter `workbench.mjs/css`, `app.js`, `index.html`, `presenter-view.mjs` and associated workbench/controller/view tests; Contact `workbench-embed.ts/css`, `App.tsx`, `light-table/LightTable.tsx` and embed tests; A's `serve_unified_workbench.py`, `presenter_assets.py` and unified-workbench tests. Read the existing dispatch/router code only where necessary to trace those interfaces. No unrelated dirty-tree changes were reviewed or edited.

The review criterion is one connected saved-evidence surface without changing image/result authority, recreating a session, issuing implicit inference, replacing original assets, or misrepresenting native availability. No scientific metric, parser, result or protocol change was proposed or evaluated.

## Closed Important 1 — Contact composition pin

Initial source evidence, using the line numbers at the first review: `tools/serve_unified_workbench.py:67` validated the composition at construction. Its `ReadOnlyHandler.dispatch` at `:97`–`101` delegated GETs to the original dispatcher. The Contact branch at `src/leaflab/app/server.py:230`–`235` read `CONTACT_ROOT` with its current static manifest, without enforcing the composition's pinned Contact-manifest SHA. In contrast, `presenter_assets.py:118`–`121` checked that pin when a presenter asset was requested.

Bounded reproduction used generated roots from `test_unified_workbench.py`, a fake server factory and socket-free handler dispatch:

1. Prepare a valid composition and confirm its Contact entry is served.
2. Replace only the generated Contact `index.html`, then recompute that fixture's valid static-manifest row and total. Leave the frozen composition unchanged.
3. Dispatch GETs for `/contact/?workbench=1` and `/presenter/`.

Initially observed: Contact returned **200 with the changed bytes**, while Presenter returned **503**. The frozen composition could therefore serve a different research build. This was not a browser test, a real build mutation or an asset read from the private bundle.

Closure: A added response-time validation in `tools/serve_unified_workbench.py:80`–`93`. Before a successful Contact document/static response, it revalidates the manifest and requires equality with the startup configuration and Contact root. Drift returns a typed 503 JSON response before headers/payload, without the successful response's cookie or fallback. The existing Host/origin/authentication and narrow framing behavior are retained.

Independent final verification: both parameterized cases in `tests/leaflab/test_unified_workbench.py:231`–`270` passed. They first accept the pinned bytes, then change generated HTML or JS and its internally consistent manifest while leaving the composition unchanged. Both responses refuse with 503 JSON and no replacement bytes/cookie. The fixture's own reader still accepts the changed bytes, proving that refusal comes from the frozen-composition check rather than malformed test input. No model or scientific rerun was used.

## Closed Minor 1 — unexpected native GET construction

Initial source evidence, using the first-review line numbers: the native guard at `serve_unified_workbench.py:115`–`116` covered known demo job/readiness prefixes, but other native paths fell through at `:140`. The inherited demo fallback at `server.py:336`–`369`, and recognition branch at `:415`–`420`, instantiated their services before rejecting an unsupported or missing job.

A second generated, socket-free probe replaced both constructors with traps. Authenticated GETs for `/api/demo/not-a-route` and `/api/recognition/jobs/` plus a synthetic 32-hex ID reached `DemoRecognitionService` and `RecognitionService`, respectively. Both responses were 503 because the traps raised. **No real service, worker, inference or model was created by the probe.** Existing POST/PATCH denial remains effective; this is not an observed inference or allowance bypass.

Closure: the current route guard at `tools/serve_unified_workbench.py:123`–`154` refuses native demo/recognition GETs before inherited service dispatch while preserving explicit saved readers. A added the constructor-trap tests; Main reports reproducing their RED and completed the minimal guard after A's capacity error. C did not wake A or modify implementation.

Independent final verification: both constructor-forbidden cases at `tests/leaflab/test_unified_workbench.py:273`–`297` passed with 503 and no constructor call. The positive preservation case at `:300`–`316` passed for demo cases, an individual case, field-guide catalog/images and saved recognition comparison. This closes the recorded paths without creating a service, worker or native owner.

## Verified integration and closed in-flight defects

- One PresenterSession remains the owner. The retained iframe is outside the replaced image root. A generated held-crop probe opened evidence and returned before releasing the request: the busy state and exact draft survived, with no duplicate fake POST.
- Parent messages require the exact frame and origin; child messages require the exact parent and origin. Saved-route validation excludes native/live/job navigation. Same-route acknowledgements avoid disturbing the retained page; requested selectors reject stale incompatible acknowledgements.
- Workspace tool memory, source-bound branch selection, explicit replay/native modes and return controls remain separate. The embedded app suppresses duplicate chrome only for exactly one `workbench=1` outer query value; standalone rendering stays present. Reduced-motion messages accept only the exact boolean message from the trusted parent and do not navigate.
- Source overlay preparation writes only a small manifest, excludes assets/data/tests from authored overlay membership, and reads canonical assets in place. Generated tests cover source drift without fallback, symlinks, traversal, duplicate/MIME/size faults, original-root preservation and refusal to reopen an existing workspace.
- A's latest dispatch-level write guard closes the earlier backup-import bypass before the original dispatcher. Native readiness is explicitly unavailable and supported native requests refuse; tested server/controller state remains inactive. This does not independently verify any old user's native allowance or process.
- Main's reported iframe CSP blocker is closed in the reviewed source: `serve_unified_workbench.py:80`–`95` permits only same-origin framing of successful explicit Contact workbench entries. The generated regression checks the narrow exception and preserves `frame-ancestors 'none'` elsewhere. I did not repeat Main's browser operation.

## Initial proportional checks retained as provenance

| Check | Result |
| --- | --- |
| `python3 tools/storage_guard.py --preflight --incoming-bytes 16793600` | Passed; bounded generated fixtures plus this compact report. |
| `node --test apps/presenter/tests/*.test.mjs` | 67 passed, 0 failed. |
| From Contact: `TSX_DISABLE_CACHE=1 node --import tsx --test tests/workbench-embed.test.tsx` | 11 passed, 0 failed. |
| `PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src /opt/anaconda3/bin/python -m pytest -q tests/leaflab/test_unified_workbench.py -p no:cacheprovider` | 22 passed, 0 failed. Generated local test-server fixtures only. |
| Generated held-crop/evidence-detour controller extension, in memory | 1 passed; busy/draft preserved, zero duplicate submissions. |
| Generated socket-free Contact drift probe | Reproduced Important 1: changed Contact 200 / Presenter 503. |
| Generated socket-free native-constructor traps | Reproduced Minor 1; no real constructors executed. |
| `node --check` for presenter workbench/app/view | All exited 0. |
| In-memory AST parsing of the serving helper, presenter-assets reader and unified tests | Passed under Python 3.11.15. |

The table records the first review, not a claim that its negative probes still reproduce after the fixes. Main's then-reported 993 React tests, typecheck, isolated Contact build and partial actual-browser checks were owner evidence, not duplicated by C.

## Narrow final verification and current owner evidence

Fresh closure command:

```sh
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src /opt/anaconda3/bin/python -m pytest -q tests/leaflab/test_unified_workbench.py -k 'contact_response_refuses_index_or_js_after_frozen_manifest_drift_without_socket or unexpected_native_get_refuses_before_service_construction_without_socket or explicit_saved_demo_and_comparison_gets_still_delegate_without_socket' -p no:cacheprovider
```

Observed: **5 passed, 22 deselected in 0.10s**. These are socket-free generated fixtures. In-memory AST parsing of the corrected helper and test passed under Python 3.11.15. Storage admission with `--incoming-bytes 1064960` passed before the generated fixtures/report update. No broader suite, browser, native runtime or real assets were replayed for closure.

Main now reports 995 React tests plus TypeScript and 67 Presenter tests passing. Main also reports all saved browser routes, exact image/branch/draft return, C-D selectors after Adaptive, retained notebook state, two-note export, pointer branch switching, honest missing-254 state and propagated reduced motion. These remain **Main-operated evidence**, not C observations. B's hover/skip fixes are in the final Contact build; Main's one read-only-preview restart and final visual check are still pending at this handoff. No screenshot fit, physical projection, comprehensive assistive-technology conformance, live inference availability or human acceptance is claimed by C.

## Assumptions, limits, rubric and handoff

Assumptions: operator-selected roots are the intended canonical retained sources; the fresh Contact build is not intentionally replaced without preparing a new composition; Main remains the sole live-preview/browser operator. Generated fixtures test software contracts, not recognition quality. Existing scientific populations, labels, uncertainty qualifications, negative findings and source rights remain authoritative and are not re-audited by this UI review.

Affected rubric areas: demonstration completeness, implementation, reproducibility and honest technical communication. No novelty, recognition gain, grade, protocol freeze or scientific-result approval follows.

Files changed by C: only `docs/UNIFIED_WORKBENCH_REVIEW_20261029.md`, created for the initial review and updated in place for this closure. Diagnostics used generated temporary roots or in-memory fixtures. No production/test edit, staging/commit, live/user browser/server operation, real image/model/result read, provider call, asset copy, PPT change, owner wake or new team was performed by C.

Self-review: traced and reproduced each original finding without real resources; inspected only its correction during closure; verified both negative paths and preservation of saved readers. All recorded findings are closed. Initial failure evidence remains labelled historical, fresh closure evidence is explicit, and Main's runtime/browser observations remain attributed. No unsupported scientific or human-approval claim is made.

Next handoff: [Main Supervisor] — FYP-1 Integration for the already-planned final preview/visual check and clean handback. This local engineering review is frozen. No further C audit, owner wake, scientific rerun, new team or Initiator approval cycle is requested.
