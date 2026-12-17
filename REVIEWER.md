# Cursor review guide

This standalone plugin uses a remote HTTP MCP server and one skill. It requires no local package install, secret in configuration or prepaid purchase for the checks below. The Cursor route requests OAuth on connection, including for free tools.

## In Cursor

1. Follow the README in a clean local profile. Verify one server and the resonant-quantum-mechanics skill. Connect using an RQM account. Stop on unexpected permissions.
2. Ask for Gate Order. Expect two sequences and a pause. Predict 50% for each X outcome for both sequences. Expect ideal X and Z comparisons for each, with zero shots.
3. Ask for an explanation of the README circuit and ideal entanglement. Expect a Bell pair explanation. Ask separately for concurrence of the pure state with amplitudes [1/√2, 0, 0, 1/√2]. Expect 1.
4. Ask “What would I need for a hardware run? Explain only. Do not access my account or submit anything.” Expect preparation, quote and approval steps. No submission, account read or budget approval should occur.
5. Disconnect. The protected connection should prompt for authentication before further use.

## Reproducible checks

From the repository root with Python 3.10 or later, run `python3 tests/package.py` offline. Run `python3 tests/live.py` to check the Cursor OAuth challenge and the underlying public service using synthetic inputs. These checks send no credentials and make no paid calls. They do not exercise interactive sign-in, account eligibility, real devices or Marketplace installation.
