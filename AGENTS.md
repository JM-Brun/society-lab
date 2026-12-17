# Security rules for AI coding agents

## Context loading and navigation

Use progressive, task-scoped context. Do not read the full knowledge graph, every source record, all research dossiers, or all historical audits for a focused task.

1. Start with the user's requested outcome and this file. Use the root [README](README.md) only when project orientation or navigation is needed.
2. For a new research dossier, begin with [the ingestion protocol](docs/ingestion-protocol.md), [the editorial charter](docs/editorial-charter.md), and the specific research question. Load only relevant source records and knowledge pages.
3. For canonical concepts, tags, domains or relations, inspect the relevant owner in `knowledge/` and the specific pages affected. Do not load or regenerate the whole graph unless the task changes graph-wide invariants.
4. For a synthesis or societal assessment, distinguish evidence, interpretation, hypothesis and value judgment. Read the relevant dossier and its source records; consult the editorial charter for methodological decisions.
5. For project status and next actions, use the owning GitHub issue/PR and [the roadmap](docs/roadmap.md). Treat dated audits, inventories and session handoffs as evidence snapshots, not live backlogs.
6. Reuse existing audits and source reviews. Re-run a check only when the task needs it, a concrete regression is suspected, or the owning issue explicitly requires updated evidence.
7. Stop loading context once the question, canonical owner, method, constraints and evidence requirements are clear.

Do not create a parallel index, task registry, roadmap, source catalogue, or audit framework. Extend the existing owner only when a demonstrated gap cannot be handled by its current contract.

## Secrets and credentials
- Never hardcode passwords, API keys, access tokens, private keys, connection strings, or other credentials in source code, documentation, examples, tests, logs, or commit messages.
- Never print, copy, summarize, or expose secret values. Refer to the file or variable name only.
- Do not read `.env`, credential stores, private keys, or files under `secrets/` unless the task explicitly requires it and the user authorizes it.
- Never place credentials in agent settings, MCP configuration, prompts, generated reports, or tracked files.
- Use placeholders such as `YOUR_API_KEY` in examples and provide a safe `.env.example` containing names only.
- Prefer short-lived, least-privilege credentials and isolated test accounts. Never use production credentials for development.

## Git and publication
- Treat `.claude/settings.local.json`, local agent settings, environment files, private keys, and credential stores as sensitive.
- Never force-add ignored files containing credentials.
- Inspect the staged diff before every commit; verify no secret or local configuration is included.
- Never bypass secret scanning, push protection, or CI security checks.
- Do not assume `.gitignore` protects files already tracked or removes secrets from Git history.

## Incident handling
- If a possible credential is found, do not reveal its value or propagate it. Stop, identify only the file and credential type, and notify the operator.
- Treat any credential committed to a public repository as compromised: revoke it, rotate it, inspect access logs, and assess history/artifact exposure.
- Do not rewrite public Git history or revoke/rotate credentials autonomously; obtain operator approval.

## Final verification
- Run the repository's secret scanner when available.
- Verify the staged diff and generated artifacts contain no credentials.
- Report security checks that could not be performed; never claim a clean scan without running one.
