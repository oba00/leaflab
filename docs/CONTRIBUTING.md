# Contributing to LeafLab

This is the existing private `oba00/leaflab` repository, not an instruction to
create a new remote. Request access from the owner. Keep repository visibility
private; invitations, public releases and license decisions remain owner-managed.
See [Current status](CURRENT_STATUS.md) before choosing a task.

## Small, reviewable changes

From your own clone, start with no unresolved local work. If local changes exist,
preserve them and resolve their ownership before updating; do not reset or clean
them away.

```bash
git status --short
git pull --ff-only
git switch -c docs/my-change
```

Choose a descriptive branch name for your task. Then:

1. Describe the problem, affected paths and expected behavior in an issue or
   pull-request description. For behavior changes, add a generated regression.
2. Make the smallest change in your owned area. Preserve frozen labels, parsers,
   sample/group membership, prediction bytes and metric denominators.
3. Run the relevant commands in [SETUP.md](SETUP.md). Use focused generated tests
   while developing; run one proportional affected selection when stable.
   Documentation-only edits need link/shell-syntax checks, not model tests.
4. Inspect and stage **explicit paths**, for example:

```bash
git diff --check
git diff -- docs/SETUP.md
git add docs/SETUP.md
git diff --cached --stat
git diff --cached
git commit -m "docs: clarify teammate setup"
git push -u origin HEAD
```

Open a pull request against `main`. Replace the example path/message with your
actual change; do not use blanket staging or force-push. Report exact changed
files, commands/results, synthetic versus real evidence, assumptions and remaining
limits. Do not claim checks you have not run.

Main/maintainer coordinates integration. Data/specialist changes go to Member A,
VLM/prompt/runtime changes to Member B, and metrics/provenance/reproducibility to
Member C. Scientific-contract or runtime changes need the affected owner review;
ordinary typo fixes do not require another research review. Preserve who
implemented, reviewed and integrated the work.

## Protect evidence and private state

Accepted JSON/JSONL, prediction streams and provenance-bound producer source are
scientific inputs, not formatting targets. Do not normalize, redact, regenerate
IDs, modify expected hashes or silently substitute a different checkpoint to pass
a check. Propose a separately versioned contract when a scientific change is
needed. Historical links can refer to omitted owner-held records.

Keep `HANDOFF_MANIFEST.json` and `VERIFICATION.json` as the unchanged 3 October
delivery baseline. Later commits have their own verification scope in
[CURRENT_STATUS.md](CURRENT_STATUS.md); the old receipts do not certify new bytes.

Use a private app workspace outside the checkout. Never commit databases,
WAL/SHM files, session URLs/tokens, credentials, active run authority, native
runtime receipts, operator/rental records, private images, model weights,
environments or bulk archives. Do not copy a running SQLite store. Any approved
saved-report backup transfer needs its own content review.

`.gitignore` is an accident-prevention aid, not a privacy scanner or rights grant.
Do not force-add ignored files or broaden the small-output allowlist for
convenience. `.gitattributes` protects scientific bytes against automatic
conversion; use LF for new documentation.

## Research and optional execution

The 5 October source study is complete and negative for net routing benefit.
[RESEARCH_PLAN.md](RESEARCH_PLAN.md) records that outcome and future gates; it is
not a training or rental queue. Do not retune prompts, select a new winner or
enable automatic overrides from the observed results.

UI/evidence work needs no paid service or model run. Optional inference needs
the owner's exact states, configuration, provenance and runtime admission.
Training, model/data acquisition, new experiments, paid resources and public
submission remain separate explicit decisions. Private access does not waive
dataset/model terms or academic obligations. AI role labels are not proof of
human authorship; students must understand, revise, attribute and defend their work.
