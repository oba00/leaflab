# Setup and bounded generated checks

Updated 5 October 2026. Clone/access instructions are in [README.md](../README.md).
Use [CURRENT_STATUS.md](CURRENT_STATUS.md) for the current delivery and checks;
the original manifest/verification are historical, not current-tree certificates.
Commands here are teammate instructions. This documentation refresh does not
install dependencies, start the app, run tests or certify a fresh machine.

## Independent runtime

Use an independently provisioned Python **3.11** with SQLite on a local POSIX
filesystem. Python 3.11.15 was used in the source environment; that is not a
certificate for other machines. Use real non-symlink directories and preserve
accepted source/JSON bytes. Each collaborator uses their own private workspace
outside this folder (0700, unchanged 2 GiB quota and 15 GiB free-disk floor).

The browser UI has no npm build or downloaded frontend dependency. Node is only
needed for JavaScript developer tests. Standard-library Python is sufficient
for retained Inspector metadata; Pillow enables optional image decoding.

```bash
cd /absolute/path/to/leaflab
export LEAF_PYTHON="$(command -v python3.11)"
test -n "$LEAF_PYTHON" && test -x "$LEAF_PYTHON"
"$LEAF_PYTHON" --version
export PYTHONDONTWRITEBYTECODE=1
export PYTHONPATH="$PWD/src"
"$LEAF_PYTHON" -B -m leaflab.app --help
bash -n 'apps/leaflab/Launch LeafLab.command'
"$LEAF_PYTHON" -B - <<'PY'
from pathlib import Path
import sys
from leaflab.inspector.evidence import PairEvidence
snapshot = PairEvidence(Path.cwd()).snapshot()
assert len(snapshot['rows']) == 940
assert [(s['source_id'], s['count']) for s in snapshot['sources']] == [
    ('plantcity', 842), ('plantseg', 39), ('imtiaz', 59)]
assert not {'torch', 'transformers', 'numpy', 'PIL', 'open_clip'} & set(sys.modules)
print('Inspector evidence authenticated: 940 rows; no model imports')
PY
```

If admission fails, report the error; do not rewrite hashes, substitute synthetic
predictions or regenerate evidence. The Inspector authenticates 11 runtime files,
3,715,313 bytes in the original baseline. That delivery contained 21 selected
output records; newer explicitly selected evidence is indexed in CURRENT_STATUS.

## Launch and expected behavior

```bash
export LEAF_LEGACY_ROOT="$PWD"
export LEAF_WORKSPACE="$HOME/Library/Application Support/LeafLab-team"
bash 'apps/leaflab/Launch LeafLab.command'
```

Keep the interpreter override in each new shell. The launcher opens an authenticated
loopback session and owns its app instance; never share tokens/session URLs. Do not
copy another user's SQLite/WAL/instance files. The retained AppleScript's historical
runtime is not a portable compiled application. No `LeafLab.app` is supplied.

**Check images** is the default page. With Pillow, own uploads can be imported and
previewed; these operations are model-free. Both specialist assets and Qwen's new
classifier receipt are absent, so analysis is unavailable rather than silently
substituted. **Try a sample** needs separately admitted source pixels, also absent.
**Evidence** opens included historical metadata and saved reports without weights.
Earlier workspaces remain visible but optional search/description/inference is not
made ready by this package. Do not execute native acceptance or research-run
scripts for setup. A missing model is an expected state, not a reason to replace
the checkpoint or change expected hashes.

For later new-image inference, ask the owner for the exact selected Compact/DINO
state, matching configuration/producer/provenance and loading instructions. Qwen
needs its pinned base plus the relevant runtime admission; the LoRA condition
also needs its exact adapter. A downloaded base is not the project-trained state,
and an old machine's acceptance receipt does not certify your hardware. See
[TEAM_ASSET_SETUP.md](TEAM_ASSET_SETUP.md) and [OPTIONAL_ASSETS.md](OPTIONAL_ASSETS.md).
There is no turnkey training or silent CPU/device/model fallback.

## Development dependencies

[requirements-dev.txt](../requirements-dev.txt) pins **pytest 8.4.1**,
**Pillow 12.2.0** and **NumPy 1.26.4**. No dependencies were installed during this documentation task.
Use an existing compatible interpreter or a separately provisioned environment:

```bash
python3.11 -m venv .venv
.venv/bin/python -m pip install -r requirements-dev.txt
export LEAF_PYTHON="$PWD/.venv/bin/python"
export LEAF_LEGACY_ROOT="$PWD"
export LEAF_WORKSPACE="$HOME/Library/Application Support/LeafLab-team"
```

This optional collaborator setup contacts the configured package index unless
offline wheels are supplied independently. It is not an automatic installer or
authorization to download models. These direct pins are not a complete historical
ML environment lock. Torch/Transformers are unnecessary for the commands below.

The fake Qwen test reuses a NumPy-backed `Tensor` helper, hence the third dependency;
it does not import a real Torch model. Run the complete focused generated selection:

```bash
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$PWD:$PWD/src" "$LEAF_PYTHON" -B -m pytest -q \
  tests/leaflab/test_testbench_runtime.py \
  tests/leaflab/test_testbench_qwen.py \
  tests/leaflab/test_testbench_api.py \
  tests/leaflab/test_testbench_lifecycle.py \
  tests/leaflab/test_testbench_records.py \
  tests/leaflab/test_testbench_backup.py \
  tests/leaflab/test_testbench_exports.py \
  tests/leaflab/test_testbench_acceptance.py \
  tests/leaflab/test_inspector_evidence.py \
  tests/leaflab/test_inspector_records.py \
  tests/leaflab/test_inspector_exports.py \
  tests/leaflab/test_inspector_previews.py \
  tests/leaflab/test_inspector_api.py \
  -p no:cacheprovider
```

These tests use generated pixels, fake runtime boundaries and temporary storage;
some use loopback HTTP. They do not load real models or certify native timing.
Generated fixture disk thresholds may differ from unchanged production limits.
Keep sibling test helpers together. Do not run the entire historical test tree as
a setup requirement: it includes omitted assets/platform-specific research work.

## JavaScript checks

Use a Node release supporting built-in `node:test`; no npm packages are required:

```bash
node --test tests/leaflab/test_testbench_view.mjs \
  tests/leaflab/test_testbench_controller.mjs \
  tests/leaflab/test_inspector_web.mjs
```

The original `VERIFICATION.json` records dated relocated results and runtime
versions, not results for today's edited checkout. Main's 3 October baseline
reported 184 Python passes, 148 JavaScript passes and an isolated metadata/import
workflow; missing Compact/Qwen assets refused with zero model workers. Those are
inherited observations, not checks repeated here or fresh-install/native proof.
Use [CURRENT_STATUS.md](CURRENT_STATUS.md) for the refresh verification and its
optional generated research-check command. Main's
[requirements-research.txt](../requirements-research.txt) includes the development
pins plus SciPy 1.17.1 and scikit-learn 1.7.1; it is a direct-pin list, not a
complete ML environment lock. Use that documented subset, not the full native
lifecycle/asset test tree. Research checks are not part of ordinary app startup,
and installing those packages neither downloads models nor authorizes a study.

## If something is unavailable

- **Private clone refused:** confirm your GitHub account has access with the
  owner. Do not share a token or change repository visibility.
- **Interpreter missing:** install/provision your own compatible Python 3.11;
  set `LEAF_PYTHON` explicitly. Do not paste a maintainer's absolute interpreter path.
- **Startup/storage refusal:** check that the checkout/workspace are real,
  absolute local directories, the workspace is outside the repo and private, and
  at least 15 GiB disk remains free. Preserve existing state; do not delete a store
  or relax the quota/headroom checks to force startup.
- **Evidence admission failure:** record the exact checked-out revision and a
  sanitized error for the owner. Preserve accepted files; never edit their digests.
- **No historical previews or inference:** expected without optional images or
  authenticated model states. Evidence statistics remain the initial workflow.

Do not post workspace databases, session links, credentials, runtime/operator
receipts or personal image paths in an issue. Report OS/Python version, the
command with private paths removed, expected behavior and focused test results.

## Portability limits

Native Windows lacks the required fcntl/UID/POSIX behavior; WSL is unverified.
Linux core POSIX operation does not provide the current macOS browser bootstrap.
A wheel includes app/web source, not evidence/experiments/catalog assets; use this
source folder. `project.py` and historical catalog links describe optional archives,
not app health. Missing previews/models are expected; consult
[OPTIONAL_ASSETS.md](OPTIONAL_ASSETS.md), not an old rental command.
