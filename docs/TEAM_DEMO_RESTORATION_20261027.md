# Previous Flowers version restored — 27 October 2026

The user rejected the comparison-first replacement and asked to use the previous
version. The replacement changed too much of the accepted appearance and did not
make the pages meaningfully better to use. Further redesign work is stopped.

## Exact restoration

- Reverted only our `ed0f70f15398839a0a35e4361093c1264fc81642` change.
- `apps/contact` is byte-for-byte the tracked tree from
  `ef4c1ae815a57aa4d1824a3d8e590d297deef4c3`, checked with Git's diff.
- The rejected implementation remains recoverable in Git history; no history
  rewrite, forced push, or removal of user research files was used.
- Restored the warm-paper Flowers theme, Tomato-first opening, saved crop and
  input tools, teaching comparisons, and adaptive saved-run workbench.
- No research result, photograph, model, private fixture, or saved workspace was
  modified. No new inference, training, model download, or GPU rental was run.

## Verification

- Frontend production build and TypeScript check passed.
- All 796 tests from the restored frontend passed, with no skipped tests.
- All 107 scoped backend/static/evidence checks passed.
- Rebuilt static bundle: 16 assets, 10,286,891 bytes. Existing runtime-font and
  large-chunk build warnings remain; these are not new failures.
- The existing preview at `http://127.0.0.1:64995/contact/#/tomato/live` serves
  the restored version. Browser checking used a separate clean browser workspace
  and did not clear or navigate existing user tabs or unsaved results.

## Boundary for subsequent design work

This restoration is not another redesign. The existing version is the baseline.
Any proposed improvement must first be shown as a focused, reversible visual and
interaction preview against that baseline, rather than replacing the entire
demo again. Do not reintroduce the rejected dark comparison-stage theme by
calling it polish. Research values must remain unchanged.
