# Decision Playground: combined independent review

30 October 2026. Owner: [Support Supervisor] — Presentation, Demo and Viva. Return to [Main Supervisor] — FYP-1 Integration.

## Outcome

**REVISE — C0 / I1 / M1.** This is a distinct, genuinely computed interaction candidate, not another Next/Inspect slideshow. Recorded-versus-calculated boundaries are substantially clear. Fix one image-readiness gap and one numerical tie-label inconsistency. This does not approve a completed 10–12-minute experience, research improvement, expert comparison or human aesthetic acceptance.

## Scope and evidence

Worktree: `/Users/virayatta/.codex/worktrees/team-demo-publish/vlm_vs_specialized_image_classification`.

Read the complete Decision Playground design specification and plan; all six production files in `apps/decision-playground/` (`index.html`, `lab.mjs`, `render.mjs`, `app.mjs`, `playground.css`, `dock.css`); both Node tests; `tools/serve_decision_playground.py`; and `tests/presentation/test_decision_playground.py`. Also inspected the unchanged `apps/presenter/ten-view-data.mjs` adapter to understand receipt/checkpoint/input validation, without changing or re-auditing the protected original implementation.

Viewed these available supplied images in `/Users/virayatta/Library/Application Support/LeafLab-Decision-Playground-20261030/`: `final-1920-recorded.png`, `final-1440-calculated-boundary.png`, `final-1920-regression.png`, and `desktop-200pct-equivalent-reflow.png`. The last is reflow evidence, not my operation or certification of actual browser zoom. Earlier `initial-1440.png`/`dock-1440.png` appearances are not the acceptance baseline.

Fresh offline checks: **19 Node tests passed** across the two files, and **17 Python route tests passed** using the existing `/opt/anaconda3/bin/pytest`, with bytecode/cache disabled. No installation or service start. An additional generated-vector check reproduced M1 below. No actual model output or study result was recomputed. Main's pointer/boundary/restore/export/browser observations and ZIP-byte verification remain Main-owned evidence, not operations performed by this reviewer.

## Preserve these strengths

- `mix` performs normalized linear probability arithmetic; `output` returns the exact retained final vector at precisely 0.5 and validates its agreement with half-plus-half. Custom mixes are separately labelled counterfactual, not trained/evaluated/promoted models.
- The envelope considers all pairwise crossings across 102 classes and retains actual interval winners rather than treating every crossing as an answer change. Next-turn jumps beyond a leading-class boundary, and stable/no-turn outcomes are explicit. Stable class IDs and the shared raw-score axis avoid relabelling or rescaling the competition opportunistically.
- Receipt hashes, input/request identity, checkpoint pins, branch/final consistency and identical A/B captures are checked by the existing adapter. The generation token rejects late receipts for obsolete selections. Preserve these guards while addressing I1.
- Selecting a capture locates recorded bounds and displays its actual input; it does not claim tile scores, attention or lesion localization. Both the correction and unfavorable regression remain immediately selectable. Training examples are labelled as class references, not retrieved evidence.
- The candidate computes changing rankings, regions and source-bound observations rather than merely revealing prepared text. Four observation slots preserve case/mix/capture and both vectors with request/receipt/checkpoint pins; export explicitly records `native_execution:false` and scenario limitations. The current source has a directly operable photograph and keyboard alternatives.
- The final renders retain the Flowers identity and readable leading results. The dock stays available; `ResizeObserver` reserves a separate scrollport rather than covering lower controls. Natural scrolling is appropriate. The study remains separate from the two selected seed-17 photographs and includes uncertainty, denominator and harms.
- Source/specification explicitly leave duration, arbitrary-image inference, new research and human acceptance pending. No unsupported full-functional-duration claim was found. The server limits local source routes and delegates retained assets/API refusals to the existing read-only packet reader; no native runtime is introduced.

## I1 — Confirm the displayed source image before publishing a ready result

**Location:** `apps/decision-playground/app.mjs`, `selectCase`, especially lines 29–49 and the catch at 50–55.

The code assigns the new photograph's `src`, awaits only its receipt, then publishes `state.context`, ready status and both score cards. There is no corresponding image-load/decode/error gate. A cached receipt can resolve before the replacement photograph decodes, briefly pairing the new heading/scores with previously painted pixels. A failed original-image read can also leave an apparently ready arithmetic/export context. The receipt-generation check does not establish what pixels the browser has displayed.

This is a source-level finding, not a browser failure I reproduced. Main should keep the generation guard and confirm the exact selected image has loaded/decoded for that generation before exposing a ready result. On image failure, retain an explicit neutral retry state and do not enable calculation/export for an unconfirmed visual source. Clear partial context/readiness on any admission failure. Selected-capture changes should likewise not leave an old popout presented as the newly selected bounds while decoding.

**Bounded proof:** cached receipt with delayed image, failed image, and rapid A→B→A selection; assert that only the latest confirmed pixels/receipt can become ready. No new model execution or change to the existing adapter is needed.

## M1 — Do not call a merely numerical near-tie an exact lower-ID tie

**Location:** `apps/decision-playground/render.mjs` line 36, compared with `lab.mjs` lines 11–13.

The renderer labels any lead below `1e-8` pp **“Exact tie · lower class ID breaks tie”**, but ranking uses the actual score difference and falls back to class ID only on equality. A valid synthetic vector `[0.5−1e−12, 0.5+1e−12, …zeros]` selects class 1 while displaying that exact/lower-ID claim; its lead is approximately `2e−10` pp. This was reproduced with the current pure functions, not research data.

Keep the arithmetic and recorded winners unchanged. Reserve the exact/lower-ID message for actual equality; use numerical/near-tie wording otherwise. Add this higher-ID, tiny-positive-lead fixture alongside the existing equal-score test.

## Rubric, attribution, limits and handoff

The demo/rubric checklists focused the review on operable depth, truthful scenario labels, source/result identity, understandable failures and evidence scope. Impact: Demo/Implementation Efforts, Presentation, defensible Q&A and reproducibility communication. Credit the existing adapter/records/assets and distinguish Main's prototype implementation from this AI-role review; no human student-authorship, novelty, grade or institutional approval is inferred.

I did not navigate or operate a browser, start/stop a preview, load models, train, call providers, acquire assets, alter the PPT/current app, upload or publish. Frozen research findings and ZIP custody were accepted as supplied, not scientifically or byte-wise revalidated here. Screenshots cannot establish functional, physical-projector or human acceptance.

**Post-snapshot integration note:** Main acknowledged I1 and reports a corrective byte/hash/dimension-bound photo-decoding helper, joint photo/receipt admission, hidden pending pixels and retained generation checks in progress. Main reports the new photo fixtures are currently RED. The 19 Node/17 Python passes above apply to the inspected pre-correction source, not that new helper. Main will record final source/screenshots and bounded closure evidence in `docs/DECISION_PLAYGROUND_20261030.md`. No correction verification or second ACCEPT is claimed by this reviewer; M1 remains recorded for Main's closure as well.

**Files changed:** only this review. **Self-review:** complete requested source/test coverage; final available renders inspected; one code-level admission risk and one reproduced copy defect isolated; calculated scenarios kept separate from evaluated research. **Next handoff:** Main closes I1/M1 with bounded fresh proof and its final browser/source checks, without another routine full review or invented second ACCEPT. Review frozen to the source and images inspected for this candidate.
