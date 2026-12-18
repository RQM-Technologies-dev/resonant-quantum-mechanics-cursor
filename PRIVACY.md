# Privacy and support

RQM Technologies LLC provides the remote quantum service. Contact [RQM support](mailto:jvg@rqmtechnologies.com) privately about access, retention or deletion. Never post private circuits, credentials, job IDs or receipts in public issues.

Claude, Cursor, ChatGPT and Codex send selected tool arguments to the RQM quantum connection ([Claude and OpenAI](https://jobs.rqmtechnologies.com/mcp/plugins/quantum), [Cursor](https://jobs.rqmtechnologies.com/mcp/plugins/quantum/cursor)). These can include search terms, predictions, circuit source, amplitudes, device choices, approval details and job identifiers. Use synthetic examples when possible. Share only inputs you are authorized to disclose. Each host processes conversations and tool data under its own privacy policy ([Anthropic](https://www.anthropic.com/legal/privacy), [Cursor](https://cursor.com/privacy), [OpenAI](https://openai.com/policies/privacy-policy)).

The host app handles OAuth credentials. RQM Account Core uses Firebase identity services. RQM and its infrastructure providers process requests and results. Approved hardware work sends the workload to the selected provider through Amazon Braket. Account, consent, job inputs and results, idempotency records, credit reservations, ledger entries and receipts may persist for execution, recovery and reconciliation. No universal deletion period is promised.

The installed configuration has no shell hooks, local credential store, analytics SDK or wallet. Tests in this repository run only when invoked separately. Account permissions include reading jobs, submitting approved work and reading balance. Paid calls can reserve prepaid credits. Acknowledging delivery can settle a previously authorized charge.
