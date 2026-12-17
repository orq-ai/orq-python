#!/usr/bin/env bash
# Run either side of the RC comparison in a fresh directory, outside the SDK.
set -euo pipefail
umask 022
scripts=$(cd "$(dirname "$0")" && pwd -P)
repo=$(cd "$scripts/../.." && pwd -P)
rc="$repo/packages/orq-rc"
phase=${1:?expected generate or compare}
bartolo=$(cd "${2:?expected Bartolo checkout}" && pwd -P)
tests="$bartolo/sdk-tests"
mkdir -p "${3:?expected artifact directory}"
artifacts=$(cd "$3" && pwd -P)
if [[ "$phase" == generate ]]; then
  baseline=$(cd "${4:?expected pinned baseline checkout}" && pwd -P)
elif [[ "$phase" != compare ]]; then
  echo "Expected generate or compare" >&2
  exit 2
fi
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cd "$work"
unset ORQ_API_KEY ORQ_MANAGEMENT_KEY OPENAI_API_KEY ANTHROPIC_API_KEY LANGCHAIN_API_KEY LANGSMITH_API_KEY
unset NODE_PATH PYTHONPATH PYTHONOPTIMIZE
export LANGCHAIN_TRACING_V2=false LANGSMITH_TRACING=false PYTHONDONTWRITEBYTECODE=1 PIP_DISABLE_PIP_VERSION_CHECK=1
go build -C "$bartolo" -o "$work/bartolo" .

if [[ "$phase" == generate ]]; then
  python3 "$tests/rc.py" generate python "$repo" "$artifacts" --baseline "$baseline"
  cd sdk
  # Only the hand-written extensions and package metadata cross this boundary.
  pkg=src/orq_ai_sdk
  cp "$rc/$pkg/_hooks/"{globalhook,registration}.py "$pkg/_hooks/"
  for path in function_tools.py py.typed langchain traced openai_agents_instrumentation; do
    cp -RL "$rc/$pkg/$path" "$pkg/"
  done
  if [[ -d "$rc/$pkg/integrations" ]]; then cp -RL "$rc/$pkg/integrations" "$pkg/"; fi
  cp "$rc/README.md" .
  python3 "$rc/scripts/prepare_readme.py"
  python3 - "$rc/pyproject.toml" <<'PY'
from pathlib import Path
import re
import sys
import tomllib

path = Path("pyproject.toml")
generated = tomllib.loads(path.read_text())["project"]
source = Path(sys.argv[1]).read_text()
manifest = tomllib.loads(source)["project"]
assert manifest["dependencies"] == generated["dependencies"]
version = generated["version"]
updated = re.sub(r'^version = "[^"]+"$', f'version = "{version}"', source, count=1, flags=re.M)
assert tomllib.loads(updated)["project"]["version"] == version
path.write_text(updated)
PY
  uv build --quiet --wheel --python 3.12 --out-dir "$artifacts"
  exit
fi

python3 "$tests/rc.py" reference python "$repo" "$artifacts"
export BARTOLO_COMPAT_RELEASE="$work/release.json"
version=$(python3 -c 'import json; print(json.load(open("release.json"))["python"])')
wheel="orq_ai_sdk-$version-py3-none-any.whl"
cp -R "$repo/tests" .
cp "$scripts/test_boundaries.py" tests/
cp "$tests"/{loopback.py,consumer.py} .
# The Google ADK extra is currently stable-only. Test it if it enters the RC.
pytest_args=(-q -rs -o asyncio_default_fixture_loop_scope=function)
if [[ ! -d "$rc/src/orq_ai_sdk/integrations" ]]; then
  pytest_args+=(--ignore=tests/test_google_adk_integration.py)
fi
for side in published candidate; do
  source="$work"
  if [[ "$side" == candidate ]]; then source="$artifacts"; fi
  envdir="$work/$side"
  UV_PROJECT_ENVIRONMENT="$envdir" uv sync --quiet --locked --project "$rc" --python 3.12 \
    --no-install-project --group dev --all-extras
  py="$envdir/bin/python"
  uv pip install --quiet --python "$py" --no-deps "$source/$wheel"
  "$py" - <<'PY' > "$side-metadata.json"
import json
import sys
from importlib.metadata import metadata
from pathlib import Path

import orq_ai_sdk

assert Path(orq_ai_sdk.__file__).resolve().is_relative_to(Path(sys.prefix).resolve())
info = metadata("orq-ai-sdk")
headers = ("Name", "Version", "Requires-Python", "Requires-Dist", "Provides-Extra")
print(json.dumps({key: sorted(info.get_all(key, [])) for key in headers}, indent=2))
PY
  "$py" -m pytest "${pytest_args[@]}" tests
  "$py" loopback.py --language python
  "$py" "$tests/python_helpers.py"
done

diff -u published-metadata.json candidate-metadata.json
echo "Python · wheel requirements and extras matched"
contract="$work/reference-lock/contract.json"
published/bin/python "$tests/python_responses.py" "$contract"
published/bin/python "$tests/python_surface.py" --capture
candidate/bin/python "$tests/python_surface.py"
for side in published candidate; do
  "$side/bin/python" "$tests/python_requests.py" reference-python.json "$side.json" "$contract"
done
diff -u published.json candidate.json
echo "Python HTTP, validation and serialization transcripts matched"
npm install --ignore-scripts --no-save --no-audit --no-fund --no-package-lock --silent pyright@1.1.414
published/bin/python "$tests/python_types.py" "$work/node_modules/.bin/pyright" "$work/candidate/bin/python"
