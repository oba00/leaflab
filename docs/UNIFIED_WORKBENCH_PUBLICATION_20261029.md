# Unified workbench — source and saved-asset release

29 October 2026. User request: push the current demo for the existing team to
review. Destination: the existing private `oba00/leaflab` repository; review
branch `codex/team-demo-2026-10-26`. The earlier remote `main` baseline was
`bf5a857d33980181fe80e9083ff297b6d47ccf05`. No force-push, merge of the team's
separate PR, experiment execution, model upload or PPT change is included.

## Scope

Source, generated-contract tests and compact handoff documents for the unified
presenter and its earlier Light Table/Field Guide dependencies. Model weights,
experiment payloads, caches, local sessions, preview builds and transport
archives remain outside Git. The existing owner preview stays running unchanged.

The optional native source is included as a dependency, but the team review
launcher is read-only and refuses inference. This release does not claim a new
native deployment or new research result. Prior expert design attribution and
internal owner/reviewer evidence remain in the source and QA documents.

## Fresh checks before publication

- Presenter: 67 tests passed.
- Contact: 995 tests passed; TypeScript check passed.
- Backend/demo/serving/package checks: 304 passed. An older pytest 7.4.4 runner
  initially misinterpreted a test helper named `setup` as an xunit hook. Renaming
  that helper to `extension_fixture` removed the collision; all eight affected
  packaging tests and the full 304-test selected suite then passed. No app/model
  behavior changed for this fix. Teammate dependency remains pytest 8.4.1.
- Browser interaction/visual checks were completed in the immediately preceding
  integration milestone, recorded in [the QA report](UNIFIED_WORKBENCH_QA_20261029.md).
  Publication changes only test naming and handoff documentation, not UI bytes.
- The new archive was read back member-by-member against all 285 verified source
  payloads. No user workspace/session directory was traversed into the archive.

These are scoped software checks, not fresh model evaluation, human approval,
or a claim of a second clean-machine installation in this publication turn.

## Exact private asset identity

Release: `unified-demo-2026-10-29`.

| Item | Identity |
| --- | --- |
| Asset | `leaflab-presenter-evidence-2026-10-29.zip` |
| Archive bytes | 20,253,258 |
| Archive SHA-256 | `203d18c26189bcff2910a145af8102e636eff293b711d192009a04593e314401` |
| Payload | 285 files / 31,221,648 bytes |
| `PRESENTER_ASSETS.json` SHA-256 | `10ae936df9bdaa3cb972f4b2f0905b9ac83d7bcdeeac910b51a51cd423c4ee0f` |
| `retained/MANIFEST.json` SHA-256 | `9a3e24648d0d35f7d684b1239bb195a8a188a9691baa951524d3c91e6c372395` |

The older `team-demo-evidence-2026-10-26` sidecar remains separately required by
Contact's source-bound research APIs. Both downloads are private team assets,
not permission to redistribute photographs publicly. No model, environment,
private runtime state or complete dataset is included.

## Verified publication

At 13:42–13:43 UTC, GitHub confirmed source commit
`96253101de856b7a461523aa27699b61918db96b` on the review branch and as the release
target. The uploaded asset is complete, with size 20,253,258 and GitHub's digest
`sha256:203d18c26189bcff2910a145af8102e636eff293b711d192009a04593e314401`,
matching the locally verified archive. Remote `main` remains at the baseline;
the team's separate PR was not merged or modified. A later documentation-only
commit records this readback without changing the released UI or archive bytes.

- [Review branch](https://github.com/oba00/leaflab/tree/codex/team-demo-2026-10-26)
- [Private saved-demo download](https://github.com/oba00/leaflab/releases/tag/unified-demo-2026-10-29)

The redundant local upload ZIP can be removed after this verification; the
canonical useful assets and current running preview must remain untouched.

## Handoff

Follow [UNIFIED_WORKBENCH_TEAM.md](UNIFIED_WORKBENCH_TEAM.md). Team review should
cover the connected saved flow, understandable labels and visual hierarchy,
exact return, keyboard/motion behavior, and errors that retain prior work.
Human rehearsal and physical projection remain open acceptance checks. The
rubric contribution is demonstrability, implementation and reproducibility;
scientific conclusions, controls and failures are unchanged.
