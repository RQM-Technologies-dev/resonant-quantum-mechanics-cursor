#!/bin/sh
# Build the ZIP that OpenAI's plugin portal takes. OpenAI does not read GitHub,
# so upload this file to the existing plugin after each release.
set -eu
root=$(cd "$(dirname "$0")/.." && pwd)
version=$(python3 -c 'import json,sys;print(json.load(open(sys.argv[1]))["version"])' "$root/.codex-plugin/plugin.json")
out="$root/dist/resonant-quantum-mechanics-openai-$version.zip"
mkdir -p "$root/dist" && rm -f "$out"
cd "$root" && zip -qr "$out" .codex-plugin .mcp.json skills assets README.md PRIVACY.md LICENSE NOTICE
echo "$out"
