# Connected demo — combined Member C review

Date: 29 October 2026. Reviewer: [Member C] — Evaluation and Reproducibility.

Outcome: **ACCEPT — Critical 0 / Important 0 / Minor 2** for the scoped internal engineering review of the latest source. The initially observed Important publisher defect is closed below. The two remaining notes are nonblocking interaction polish, not scientific-result defects. This is not human, institutional, accessibility-conformance or independent scientific approval.

## Scope and criteria

Reviewed the approved connected-demo design and plan; `journey.mjs`, `journey.css`, `app.js`, `index.html`, `ten-view.mjs`, `presenter-view.mjs`; the existing receipt-binding adapter; generated journey/controller/branch tests; and `tools/stage_presenter_journey.py` with its generated tests. Reviewed Main's `docs/CONNECTED_DEMO_QA_20261029.md` as attributed operator evidence, not a replay of its browser/native checks.

Criteria were preserved task/photo/result ownership; exact measured branch vectors without interpolation or automatic inference; truthful loading/missing/read-failed states; keyboard/focus continuity; additive publication with old members preserved; and accurate separation of code tests, operator observations and scientific claims.

## Findings

### Closed Important: symlinked publication destination

The earlier helper could write the first new payload through a pre-existing `root/demo` symlink before its readback rejected the path. A generated temporary-directory probe observed an outside `app.js`, an unchanged manifest and a prepared intent marker after refusal. No real bundle was involved.

The latest `tools/stage_presenter_journey.py:38`–`40` now requires `demo` to be a real canonical directory during preparation, before intent or payload writes. `tests/leaflab/test_presenter_journey.py:98`–`107` reproduces the symlink setup and requires no intent, no outside release directory and unchanged original manifest bytes. That regression and all ten helper cases passed freshly. This closes the observed pre-existing-parent defect; it is not a claim of adversarial concurrent-filesystem or power-loss durability.

### Minor 1: delayed receipt completion can override a subsequent focus choice

At `apps/presenter/app.js:196`, a pending branch entry focuses `.tv-stage` whenever it becomes available. The flag survives the loading panel. If the user moves focus to another control while the receipt is pending, the later render still focuses the stage.

A generated in-memory controller extension held the receipt promise, moved focus to another control, then supplied a valid synthetic result. It observed `userMovedFocus: true` and `focusForcedToStage: true`. The existing controller completed with one passing generated test; its three POSTs were fake fixture requests, not native calls. This was a controller-level reproduction, not a browser observation.

Small correction: retain the useful direct-entry focus behavior, but transfer focus after an asynchronous load only if the user still owns the loading/entry focus. Acceptance check: moving focus elsewhere during the held read must survive completion; an uninterrupted direct entry must still focus the stage.

### Minor 2: receipt drawer heading conflates loading with absence

At `apps/presenter/app.js:340`, every branch context without `result` receives the heading “No branch receipt available,” including `ctx.loading`. The main loading panel and explanatory drawer body are already truthful, and no scores are fabricated.

The same held-read probe opened Source & scores and observed both the unavailable heading and the body “Reading the exact stored CPU receipt.” Use a loading-specific heading, keeping missing and failed-read wording distinct. Acceptance check: the drawer during a held read must say loading/reading, not absence, and remain unscored.

## Verification and evidence status

Fresh checks in the shared publisher worktree:

| Check | Observed result |
| --- | --- |
| `python3 tools/storage_guard.py --preflight --incoming-bytes 3162112` | Passed; no files changed. Budget covers generated temporary fixtures and this compact report. |
| `node --test apps/presenter/tests/*.test.mjs` | 55 passed, 0 failed. |
| `PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src /opt/anaconda3/bin/python -m pytest -q tests/leaflab/test_presenter_journey.py -p no:cacheprovider` | 10 passed, 0 failed. |
| `node --check` on `app.js`, `journey.mjs`, `ten-view.mjs`, `presenter-view.mjs` | All exited 0. |
| In-memory `ast.parse` of the helper and its test | Passed under Python 3.11.15. |
| Generated delayed-receipt controller probe | 1 passed; reproduced both Minor notes without source edits. |

The generated suites support the three-stop navigation, explicit handoff, preserved drafts/returns, discrete branch selection, read-failure refusal, unknown upload truth and additive static-reader publication. Source inspection found no new model submission in journey or branch selection. Existing receipt validation binds the expected image/request/model identities and branch/final values; this review did not read or recompute real result files.

Main reports the final `connected-v2.html` release, six new members totaling 108,142 bytes, reader status/MIME/size/SHA checks, unchanged native PID 90851 and budget, actual correction/regression/study-return/loading/retry/missing flows, both desktop sizes, zero browser POSTs and zero page errors. Main also reports its final 55 Node / 72 affected Python checks passing; my independent Python rerun was the ten helper cases above, not that broader set. These remain **Main-operated evidence** documented in the QA record and checkpoint. I did not contact the server, inspect private screenshots/results, claim protected browser spaces or independently measure process/budget preservation.

## Assumptions, limitations and rubric effect

Assumptions: Main is the sole publisher; the existing private bundle and shared receipt/session modules retain their accepted authority; no hostile same-owner filesystem substitution occurs between checks. Generated fixtures demonstrate contracts, not recognition quality.

Limits: no browser, native inference, real image/model/result inspection, provider/network activity, full scientific suite, PPT, Git action or empirical recalculation was performed. Physical projection, timed rehearsal, human tryout and comprehensive assistive-technology testing remain outside this review. The demo does not establish generalization, calibrated confidence, crop truth, a teaching mechanism or improved scientific results.

Affected rubric areas: implementation, reproducibility and technical communication, with critical interpretation supported by visible case/study limitations. Shared scientific labels, parser, metrics and frozen protocol are unaffected by this review. No score, grade, novelty, protocol or scientific-result status is changed.

## Files changed, self-review and handoff

Only `docs/CONNECTED_DEMO_REVIEW_20261029.md` was created by this review. Production/test changes, publication and browser QA are Main's work; existing B supplied the flow review. All diagnostic fixture changes were in memory or generated temporary directories. Unrelated worktree contents were preserved; nothing was staged or committed.

Self-review: checked latest source after Main's fix; separated the closed Important finding from remaining Minor notes; recorded actual fresh counts; distinguished generated evidence from Main's operator claims; made no scientific or human-approval inference. The report is a single combined internal review, not a request for another broad review cycle.

Next handoff: [Main Supervisor] — FYP-1 Integration for final clean handback. The two Minor checks can be addressed with focused generated regressions in normal integration; no Initiator approval or scientific rerun is needed for that scoped polish.

## Main integration closure — after this review

Main closed both Minor notes in the small v4 UI release. New generated focus/
heading contracts went RED→GREEN; the complete Node suite is57pass. In the actual
held-receipt browser check the drawer heading was “Reading the saved branch
receipt”; focusBefore/focusAfter were both the receipt trigger, while uninterrupted
direct entry still focused the stage. Regression outputs remained91.71/53.70%,
with0POSTs/0page errors. `minor-closeout-v4.json` and final handoff are linked from
[Main QA](CONNECTED_DEMO_QA_20261029.md). This appendix is Main's observed closure,
not a new reviewer verdict or human/accessibility/scientific approval.
