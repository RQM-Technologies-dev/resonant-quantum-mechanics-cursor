"""Check standalone plugin wiring without network access."""
import json
import re
from pathlib import Path

root = Path(__file__).resolve().parents[1]
name = "resonant-quantum-mechanics"
manifest = json.loads((root / ".cursor-plugin/plugin.json").read_text())
assert manifest["name"] == name
assert re.fullmatch(r"\d+\.\d+\.\d+", manifest["version"])
assert manifest["repository"] == f"https://github.com/RQM-Technologies-dev/{name}-cursor"
assert manifest["license"] == "Apache-2.0"
for key in ("skills", "logo", "mcpServers"):
    path = (root / manifest[key]).resolve()
    assert path.is_relative_to(root) and path.exists(), key
assert (root / manifest["logo"]).read_bytes().startswith(b"\x89PNG\r\n\x1a\n")
config = json.loads((root / manifest["mcpServers"]).read_text())
assert config == {"mcpServers": {name: {
    "type": "http",
    "url": "https://jobs.rqmtechnologies.com/mcp/plugins/quantum/cursor",
    "auth": {"CLIENT_ID": "rqm-cursor-quantum", "scopes": ["jobs.read", "jobs.run", "balance.read"]},
}}}
skill = (root / manifest["skills"] / name / "SKILL.md").read_text()
assert skill.startswith(f"---\nname: {name}\ndescription: ") and "\n---\n" in skill
for term in ("explicit approval", "settle", "idempotency_key", "quote_variational_budget"):
    assert term in skill
for file in ("README.md", "PRIVACY.md", "REVIEWER.md", "LICENSE", "NOTICE"):
    for link in re.findall(r"\]\(([^)]+)\)", (root / file).read_text()):
        if not link.startswith(("https://", "mailto:")):
            assert (root / link).is_file(), link
claude = json.loads((root / ".claude-plugin/plugin.json").read_text())
assert claude["name"] == name and claude["version"] == manifest["version"], "host versions must match"
assert claude["skills"] == manifest["skills"], "hosts must share one skill folder"
assert json.loads((root / claude["mcpServers"]).read_text()) == {"mcpServers": {name: {
    "type": "http", "url": "https://jobs.rqmtechnologies.com/mcp/plugins/quantum"}}}
assert claude["privacyPolicyUrl"].endswith("/PRIVACY.md")
codex = json.loads((root / ".codex-plugin/plugin.json").read_text())
assert codex["name"] == name and codex["version"] == manifest["version"], "host versions must match"
assert codex["skills"] == manifest["skills"] and codex["mcpServers"] == claude["mcpServers"]
ui = codex["interface"]
for key in ("displayName", "shortDescription", "longDescription", "developerName", "category", "capabilities",
            "composerIcon", "logo", "websiteURL", "supportURL", "privacyPolicyURL", "termsOfServiceURL"):
    assert key in ui, key
assert len(ui["displayName"]) <= 30 and len(ui["shortDescription"]) <= 30
for icon in (ui["composerIcon"], ui["logo"]):
    assert (root / icon).is_file(), icon
assert not re.search(r"\b(Claude|Cursor|ChatGPT|Codex)\b", skill), "shared skill must stay host-neutral"
print(name, manifest["version"], "package checks passed (Claude + Cursor + OpenAI)")
