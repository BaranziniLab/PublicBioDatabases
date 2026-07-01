#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"
mkdir -p dist
rm -f "dist/unifiedpublicdatabaselookupagent.brxt"
zip -qr "dist/unifiedpublicdatabaselookupagent.brxt" manifest.json README.md LICENSE NOTICE pyproject.toml uv.lock src skills -x '*/__pycache__/*' '*.pyc' '.venv/*'
echo "dist/unifiedpublicdatabaselookupagent.brxt"
