# Focused polish: native pixel-trace fix

Date: 26 October 2026. Source baseline: `1add6269ca9d4f83fe2959650a3c6dff26932a64`.
This is a bounded repair of the existing Claim Test / Flowers-themed demo, not
a new design or experiment. Tomato remains the default. Saved predictions,
scientific values, populations, unavailable-asset states and provenance are unchanged.

## What was actually wrong

The exact-input inspector's captured-pixel animation could appear below the
tool instead of travelling between its two image panes. A real browser exposed
the cause: native `DOMRect` dimensions are inherited accessors, not enumerable
own properties. Spreading a rect silently omitted the target's box. The ghost
therefore received no `left`, `top`, `width` or `height` CSS values.

The production repair copies those four measured fields explicitly. It keeps
the same selected capture, exact pixels, 240 ms motion, cancellation rules and
stationary destination. No CSS theme, recognition result or crop geometry was changed.

Two regression cases now use prototype-backed, non-enumerable DOMRect getters,
covering both capture and crop paths. The capture case failed before the fix
(1 failed / 24 passed), then the file passed all 25 tests. Focused preservation
checks passed all 55 tests.

A separate test-only CSS hook also needed repair: its synchronous pass-through
load hook could reject a legitimate null CommonJS source from the JSX runtime.
The test now resolves only `.css` imports to an empty module, leaving other
module loading untouched. All rendering, zero-native-call and cleanup assertions
remain. This was not established as a Node-26-only defect or cache corruption.

## Fresh verification

- Main's final complete frontend run: **776 passed, 0 failed/skipped/cancelled**,
  Node 26.4.0, 5.217 seconds. Typecheck and production build both exited 0.
- Member C independently ran the final suite on Node 23.8.0, 24.19.0 and 26.4.0:
  **776 passed** on each. Existing locked dependencies were reused, not installed again.
- Member B reviewed the final three-file patch: internal **ACCEPT C0/I0/M0**.
  This is an AI code review, not independent human/scientific approval.
- The deployed build's 16 assets, **10,262,750 bytes**, were fetched from the
  actual server and matched their allowlisted sizes and SHA-256 values.
  Build warnings about runtime font resolution and large chunks remain;
  successful asset delivery is not a claim of bundle optimization.

Browser checks used a clean, separately owned Chromium workspace against the
actual Python-backed app, without touching the user's original tabs or workspace:

1. Tomato saved comparison: actual crop hover stays transparent; hover does not
   commit selection. The earlier-region center overlaps the selected region,
   so its exposed area was used for the hover check.
2. Explain / capture 8: native DOMRect has no enumerable keys, yet the fixed
   ghost receives a 118 × 118 px box and appears between the correct panes.
   Selected output pixels match capture 8. Before/after screenshots were retained.
3. Thumbnail error/retry, rapid 9 → 2 selection and Home/End keyboard checks:
   selected capture, branch, focus and all nine raw score strings remain coherent.
   The thumbnail error was deliberately injected as a test, not a real corrupt asset.
4. Historical graph → 14 Compact-only cases → T002 facts → close: the exact
   14-record filter survives. Hovering Qwen-only's two cases does not change the
   committed group. Missing original T002 stays explicitly unavailable; no
   generated photograph is substituted.
5. Flowers control lens: common −1 to +6 pp and detail −0.5 to +0.5 pp rulers
   show the same C−D estimate and interval. The interval crosses zero; unresolved
   pairing benefit is not equivalence. Returning restores the caller's C−B selection.
6. All four adaptive interpretations retain their separate requirements,
   observations and consequences. The Bridge stays a separate 1,020-photo
   validation supplement: six new fits / twelve reused endpoints, not equal cost
   or a repair of the failed adaptive criteria.
7. Narrow emulation: 390 px with reduced motion enabled and 320 px with normal
   motion both had body width equal to viewport width, no lingering ghost and
   unchanged selected capture/scores. These were actual readbacks, not assumed
   device settings. Desktop interaction screenshots used the browser's actual
   1294 × 853 viewport.
8. Research index: all 38 records remain separated into 18 Tomato, 15 Flowers
   and 5 historical records. Finish opens the bounded conclusion; Resume returns
   to the originating research-index view.

Earlier A-086 checks of exports and other untouched surfaces remain historical
evidence, not newly rerun checks. Native Safari/WebKit, physical phones/projectors,
full assistive-technology review and a new viewer's five-second comprehension
test remain open human/platform acceptance gates.

## Delivery and storage

The updated local preview uses a separate application-support build and workspace:
`LeafLab-Polish-Trace-Fix-20261026`, port 64993. Its entry bundle is
`index-CVel-R8C.js`; existing `style-BIiqhrks.css` is unchanged. The original
58815 and 51599 previews and their saved work were preserved.

Private browser proof is kept outside Git under the canonical project's
`outputs/advanced_polish/20261026/trace-fix/`. Only the three small source/test
changes and this report belong in the commit. After verification, 76 temporary
private inputs (17,204,195 bytes), the dependency symlink and the duplicate
checkout build (17 files, 10,266,125 bytes including its manifest) were removed;
the single useful application-support preview remains available. Canonical
evidence, installed dependencies and existing release archives are not removed.
All removed input bytes were first checked against the existing expert archive;
the 30 corresponding files present in the canonical checkout were also verified
and left intact. The initial cleanup refused before mutation when generated
caches were absent from that checkout, then proceeded only after archive-based
recoverability was verified. Screenshots and receipts were moved, not duplicated.

No new inference, training, model download, GPU rental, dataset upload or provider
action was performed. This repair needs no new training and does not claim to
improve late-blight recognition or turn a negative research result positive.
