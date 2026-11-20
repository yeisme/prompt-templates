#!/usr/bin/env bash
set -euo pipefail

root=$(cd "$(dirname "$0")/.." && pwd)
count=0
for solution in "$root"/solutions/image/pose-gallery-* "$root"/solutions/image/costume-gallery-*; do
  test -d "$solution"
  test -f "$solution/solution.json"
  test -f "$solution/prompts/main.en.md"
  test -f "$solution/contracts/main.en.json"
  test -f "$solution/docs/template-zh-CN.md"
  python3 - "$solution/solution.json" "$solution/contracts/main.en.json" <<'PY'
import json
import pathlib
import sys
solution = json.loads(pathlib.Path(sys.argv[1]).read_text())
contract = json.loads(pathlib.Path(sys.argv[2]).read_text())
assert solution['schema_version'] == 'promptrepo.solution.v0.1'
assert solution['package_id'] == 'image'
assert solution['rights'] == 'internal'
assert 'en' in solution['locales'] and 'zh-CN' in solution['locales']
assert all(template['locale'] == 'en' for template in solution['templates'])
assert contract['license'] == 'internal'
assert contract['locale'] == 'en'
PY
  count=$((count + 1))
done

test -f "$root/docs/pose-costume-extraction.md"
! grep -R -nE 'https?://[^ ]+\.(png|jpg|jpeg|webp)|缩略图.*https?://|原图.*https?://' "$root/solutions/image" "$root/docs/pose-costume-extraction.md"
printf 'image template families checked: %s\n' "$count"
