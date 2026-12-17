"""Anonymous checks with fixed public inputs only. Run with python3 tests/live.py."""
import json
import re
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import Request, urlopen

BASE = "https://jobs.rqmtechnologies.com/mcp/plugins/quantum"
META = "https://jobs.rqmtechnologies.com/.well-known/oauth-protected-resource/mcp/plugins/quantum"
HEADERS = {"Content-Type": "application/json", "Accept": "application/json, text/event-stream"}


def rpc(method, params, url=BASE):
    payload = {"jsonrpc": "2.0", "id": 1, "method": method, "params": params}
    with urlopen(Request(url, json.dumps(payload).encode(), HEADERS), timeout=30) as response:
        body = response.read().decode()
    data = next((line[5:] for line in body.splitlines() if line.startswith("data:")), body)
    result = json.loads(data)["result"]
    if result.get("isError"):
        raise RuntimeError(result["content"][0]["text"][:200])
    return result


def main():
    try:
        rpc("initialize", {"protocolVersion": "2025-06-18", "capabilities": {},
                           "clientInfo": {"name": "cursor-package-check", "version": "1"}}, BASE + "/cursor")
    except HTTPError as error:
        assert error.code == 401 and META in error.headers["WWW-Authenticate"]
    else:
        raise AssertionError("Cursor initialization must challenge anonymous clients")
    with urlopen(META, timeout=15) as response:
        metadata = json.load(response)
    assert metadata["resource"] == BASE
    assert set(metadata["scopes_supported"]) == {"jobs.read", "jobs.run", "balance.read"}
    tools = {t["name"]: t for t in rpc("tools/list", {})["tools"]}
    print("OAuth challenge and resource verified. Public descriptors:", len(tools))
    skill = (Path(__file__).resolve().parents[1] / "skills/resonant-quantum-mechanics/SKILL.md").read_text()
    referenced = set(re.findall(r"`([a-z_0-9]+)`", skill))
    assert referenced <= tools.keys(), referenced - tools.keys()
    print("Skill tool references verified:", len(referenced))
    circuit = {"schema_version": "0.2", "qubits": 2, "operations": [
        {"gate": "h", "targets": [0]}, {"gate": "cx", "targets": [1], "controls": [0]}]}
    source = 'OPENQASM 3.0;\ninclude "stdgates.inc";\nqubit[2] q;\nh q[0];\ncx q[0], q[1];'
    checks = [
        ("describe_quantum_capabilities", {"view": "overview"}),
        ("learn_quantum_circuit", {"lesson": "entanglement"}),
        ("learn_quantum_gate_order", {}),
        ("learn_quantum_gate_order", {"predictions": [
            {"circuit_id": key, "probabilities": {"+": 0.5, "-": 0.5}}
            for key in ("rx_then_rz", "rz_then_rx")]}),
        ("find_learning_resources", {}),
        ("explain_quantum_circuit", {"source_format": "openqasm3", "source": source}),
        ("analyze_quantum_entanglement", {"circuit": circuit}),
        ("analyze_quantum_coupling", {"circuit": circuit}),
        ("compare_quantum_coupling", {"original_circuit": circuit, "optimized_circuit": circuit}),
        ("analyze_pure_state_entanglement", {"amplitudes": [{"real": x} for x in (2**-0.5, 0, 0, 2**-0.5)]}),
        ("audit_coherent_errors", {"source": source}),
    ]
    for name, arguments in checks:
        assert name in tools
        result = rpc("tools/call", {"name": name, "arguments": arguments})
        value = result.get("structuredContent") or json.loads(result["content"][0]["text"])
        assert value and not value.get("error"), name
        if name.startswith("learn_"):
            assert value["shots"] == 0
            assert value["stage"] == ("compare" if "predictions" in arguments else "predict")
            if "predictions" in arguments:
                assert len(value["results"]) == 2
        elif name == "describe_quantum_capabilities":
            assert not value["execution_performed"] and not value["funds_reserved"]
        elif name == "find_learning_resources":
            assert value["resources"]
        elif name == "explain_quantum_circuit":
            assert value["status"] == "complete" and value["explanations"]
        elif name == "analyze_pure_state_entanglement":
            assert abs(value["concurrence"] - 1) < 1e-9 and not value["execution_performed"]
        elif name == "audit_coherent_errors":
            assert not value["hardware_jobs"] and not value["funds_reserved"] and value["model"]
        else:
            assert value["analysis"] and value["billing"] == "existing_public_free_endpoint"
        print("PASS", name, value.get("stage", ""), flush=True)


if __name__ == "__main__":
    main()
