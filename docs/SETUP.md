# Setup and bounded generated checks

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
cd /absolute/path/to/leaflab-team-handoff-20261003-v2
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

These are teammate instructions, not checks performed by the documentation owner.
If admission fails, report the error; do not rewrite hashes, substitute synthetic
predictions or regenerate evidence. The Inspector authenticates 11 runtime files,
3,715,313 bytes. The 21-file output allowlist also contains interpretation records.

## Launch and expected behavior

```bash
export LEAF_LEGACY_ROOT="$PWD"
export LEAF_WORKSPACE="$HOME/Library/Application Support/LeafLab-team-v2"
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
made ready by this package. Do not execute the native acceptance script for setup.

## Development dependencies

[requirements-dev.txt](../requirements-dev.txt) pins **pytest 8.4.1**,
**Pillow 12.2.0** and **NumPy 1.26.4**. No dependencies were installed during this documentation task.
Use an existing compatible interpreter or a separately provisioned environment:

```bash
python3.11 -m venv .venv
.venv/bin/python -m pip install -r requirements-dev.txt
export LEAF_PYTHON="$PWD/.venv/bin/python"
```

This optional collaborator setup contacts the configured package index unless
offline wheels are supplied independently. It is not an automatic installer or
authorization to download models. These direct pins are not a complete historical
ML environment lock. Torch/Transformers are unnecessary for the commands below.

The fake Qwen test reuses a NumPy-backed `Tensor` helper, hence the third dependency;
it does not import a real Torch model. Run the complete focused generated selection:

```bash
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$PWD/src" "$LEAF_PYTHON" -B -m pytest -q \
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

Main's final `VERIFICATION.json` records actual relocated results and runtime versions.
Instructions are not a claim those checks ran on an independent fresh machine.
Main reported this relocated Python selection **184 passed / 7.50s**, all current
app JavaScript tests (`node --test tests/leaflab/*.mjs`) **148 passed**, and isolated
HTTP evidence save/restart/export plus generated PNG import/preview/reopen passed.
Missing Compact/Qwen assets refused with 503 and zero model workers; original-tree
and private-store reads were blocked. These are attributed Main observations, not
tests replayed by the documentation owner, model acceptance or fresh-install proof.

## Portability limits

Native Windows lacks the required fcntl/UID/POSIX behavior; WSL is unverified.
Linux core POSIX operation does not provide the current macOS browser bootstrap.
A wheel includes app/web source, not evidence/experiments/catalog assets; use this
source folder. `project.py` and historical catalog links describe optional archives,
not app health. Missing previews/models are expected; consult
[OPTIONAL_ASSETS.md](OPTIONAL_ASSETS.md), not an old rental command.
