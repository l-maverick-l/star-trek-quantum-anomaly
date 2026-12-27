# Codex project instructions

## Automatic sub-agent delegation

For every request about Star Trek: Quantum Anomaly, choose whether to delegate based on the work involved. The project owner requests automatic sub-agent use under the rules below. Start the appropriate sub-agent as part of the task without waiting for a separate request.

- **GPT-6.2 Sol, Medium** is the default for gameplay features, ordinary bug fixes, UI, balancing, and build work. The main agent handles straightforward requests directly. For larger requests, delegate independent implementation, investigation, or verification to a Sol sub-agent when it can work in parallel.
- **GPT-6.3 Astra, Medium** handles focused investigations across game systems and broad repository reviews. Use **High** for difficult Three.js rendering or performance bugs, major architecture changes, and regressions spanning browser and Android. Assign a bounded investigation or review and have the main agent integrate the findings.
- **GPT-6 Luna, Medium** handles standalone documentation, changelog drafting, and other well-defined housekeeping when it can run independently of the main task. Keep quick answers and trivial edits in the main thread.

Start with one sub-agent when delegation is useful. Add more only for independent work that clearly benefits from running in parallel. Give each agent a specific deliverable and relevant files or context. Avoid duplicate repository scans and overlapping edits. The main agent owns integration and final verification. If the selected model or sub-agent tooling is unavailable, use an available agent when it can still help or continue in the main thread.

Apply these rules to each request. The model mix follows the work involved, with no fixed percentage targets.
