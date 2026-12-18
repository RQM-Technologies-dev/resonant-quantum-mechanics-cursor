<img src="assets/icon.png" alt="RQM" width="88">

# Resonant Quantum Mechanics for Claude and Cursor

Explore a quantum circuit from Claude or your editor. One skill and one RQM server back both hosts, so an update here reaches each of them. Ask why gate order changes a measurement, inspect a Bell pair, or prepare a hardware experiment with a price you can review before spending.

**Free after connection** · Lessons, resource search, OpenQASM 3 explanations, supported ideal-state analysis and modeled coherent-error audits.

**Prepaid through RQM** · Simulation, circuit assurance, compilation, verified optimization and eligible Amazon Braket hardware workflows. Availability depends on the account, device and current service conditions. Claude and Cursor subscriptions do not include RQM credits.

## Connect in Claude

Add **Resonant Quantum Mechanics** from the Claude plugin directory, then sign in to your RQM account when Claude asks. The connection and its scopes are defined in [.mcp.json](.mcp.json). Never paste credentials into chat.

## Connect in Cursor

1. Clone this repository. For a temporary local session with the Cursor CLI, run the commands below. For desktop testing, place the repository in `~/.cursor/plugins/local/resonant-quantum-mechanics` and reload Cursor. Preserve any existing installation and use a single connection for this server.
2. In a local chat, connect **resonant-quantum-mechanics**. Sign in to the intended RQM account through Cursor. Review the requested scopes in [mcp.json](mcp.json) for job reads, job execution and balance reads. Never paste credentials into chat.
3. Start with a free prompt. If Cursor reports that authentication is required, reconnect through its MCP settings. Cloud sessions have separate connections.

```sh
git clone https://github.com/RQM-Technologies-dev/resonant-quantum-mechanics-cursor.git
cd resonant-quantum-mechanics-cursor
agent --plugin-dir "$PWD"
```

## Try a free exercise

> Teach me Gate Order. Show me both circuits and wait for my X-basis predictions before revealing the answer.

Or ask Cursor to explain this OpenQASM 3 circuit and analyze its ideal entanglement without submitting a job.

```qasm
OPENQASM 3.0;
include "stdgates.inc";
qubit[2] q;
h q[0];
cx q[0], q[1];
```

The Hadamard creates a superposition. The controlled X correlates the two qubits, yielding equal ideal probabilities for 00 and 11. This is a mathematical prediction. It says nothing about a particular device's error rate.

## When you need execution

Ask for a pre-run assurance report price or a hardware plan first. A useful prompt is “Plan 100 shots for this circuit. Show eligible devices and an itemized quote for my chosen device. Stop before submission.”

Software jobs require sufficient [RQM credits](https://www.rqmtechnologies.com/account/credits), a saved spending policy and approval of the input and price ceiling. Hardware requires a fresh approved quote. Iterative work needs a separate budget. A connection alone gives no spending approval. If delivery is interrupted, recover the existing job. Retrieval may settle its approved charge. Cancellation and refunds depend on the original terms.

[Privacy and support](PRIVACY.md) · [Reviewer checks](REVIEWER.md) · [Apache 2.0](LICENSE)
