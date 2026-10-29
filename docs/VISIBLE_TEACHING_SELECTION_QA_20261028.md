# A-092 — visible teaching-input selection

Date: 28 October 2026. Scope: the user's feedback that selectable options must show an obvious change. This is an interaction repair to A-091, not another art-direction change or a new experiment.

## What changed

- The old disconnected thumbnail strip is now a focused input viewer. All ten choices, one large authentic saved capture and its exact recorded crop location are visible together.
- “Inspect 10 views,” “Enlarge this input” and selecting a student-view node open the same viewer. Inside it, each choice immediately changes the pixels, selected label, location rectangle and bounds.
- A/B still visibly changes the teaching graph from zero to ten matching-view targets. Both whole-study result columns remain visible and invariant; selecting a historical input does not invent a per-view prediction.
- Escape/Return restore the originating control. Arrow keys and Home/End operate the ten options; Tab/Shift+Tab stay within the current modal controls, including recovery. Background chapter/presenter/replay shortcuts are ignored while inspection is open.
- The same Flowers theme and Tomato default remain. No new asset, dependency, model, inference or training was introduced.

The diagnosed problem was presentation, not a dead click handler: the old selection changed a 156px preview above the strip, partly clipped after scrolling. The new viewer removes that separation.

## Verification

- New regressions first failed for the missing viewer and its actions. Implementation passed the focused 18 teaching/outcome/inspector checks.
- Actual browser inspection then found that native reverse Tab could cross into browser chrome. A fourth inspector regression failed before adding explicit first/last wrapping. The corrected browser checks passed both directions.
- Final complete frontend suite: **956 passed, 0 failed, 0 skipped**; TypeScript passed.
- Final build: **16 assets, 10,482,652 bytes**. All sixteen served assets matched exact size, SHA-256 and MIME. The unchanged 10MiB cap has **3,108 bytes** remaining; budget or restructure before adding features/assets.
- Actual browser: all ten distinct image URIs matched their selected thumbnail; every geometry rectangle matched the recorded bounds. Fixed results remained identical. Diagram-to-viewer selection, exact close/Escape return, global shortcut blocking, arrow wrap and native focus were exercised.
- Failed source refresh retained the exact last-authenticated image with an explicit in-viewer warning. Retrying restored it in place with focus on the viewer heading. A separately simulated missing image showed unavailable, not another capture; retry restored the same index.
- System reduced motion produced the same immediate selection with no animation. The large image, location diagram and all ten choices fit together at **1280×800**; the 1440×900 composition was also visually inspected. Existing Instrument Serif loaded.
- Teach → completed A/B Compare → saved observation return → refresh → notebook download → Tomato were exercised. The exported note retained A/view1 and declared `new_inference:false`, `scientific_record:false`.
- Preview boundary readback: read-only, zero blocked write attempts and no `torch`, `numpy` or `PIL` modules loaded.

Generated QA files are outside Git at `/Users/virayatta/Library/Application Support/LeafLab-VisibleSelection-20261028/qa/`. `interaction-checks.json` retains the initially failed native-focus check honestly; `recovery-flow-checks.json` records its corrected forward/backward checks. Other evidence: `final-flow-checks.json`, `served-and-export-verification.json`, `observation-notebook.json`, and actual desktop PNGs. No duplicate model or experiment tree was created.

## Preview and remaining boundaries

New isolated read-only preview: <http://127.0.0.1:56515/contact/>. Teaching route: <http://127.0.0.1:56515/contact/#/tomato/light-table?tool=teaching>. Server PID19937, session9929; build/runtime root `/Users/virayatta/Library/Application Support/LeafLab-VisibleSelection-20261028`.

The current captures are historical B/17 examples, not paired A/B test photographs or measured per-view teacher outputs. The location diagram is a recorded coordinate frame, not a reconstructed original photograph or an explanation of the model's decision. The A/B completed study remains 86.82% → 91.21% mean macro recall, approximately +4.40pp, with gains and harms preserved.

Existing-owner combined review and final browser handback are recorded at closeout below. No new expert ZIP, Git commit/push, provider action or scientific retry is included. Old user tabs, preview55465 and notes remain untouched. Human presentation acceptance, physical projection and assistive-technology rehearsal remain separate from these browser checks. No new training is needed for this repair.

## Closeout

Existing Member C, on requested 6.1 Sol Max, completed the [single combined review](VISIBLE_TEACHING_SELECTION_REVIEW_20261028.md): **ACCEPT C0/I0/M0**, including the final Tab handler and four fresh inspector checks. C is idle/frozen. Main's final suite/build/served/browser figures above supersede interim figures attributed in that review; they are not presented as C's independently rerun checks.

Browser space19 finished once, keeping only clean result-p2 and closing QA-p1 after its notebook was exported. The clean page first verified Tomato/microscope with zero notes, then opened Flowers Teach, B/view5 and its input viewer for the user to try. `qa/clean-handback.json` records that sequence. No previously user-owned page was claimed, reloaded, closed or changed. The temporary canonical dependency symlink was removed after review/testing; no dependency files were deleted. Mixed source work is preserved uncommitted. No routine implementation/review wake remains for this repair.
