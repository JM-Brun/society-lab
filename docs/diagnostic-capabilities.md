# Diagnostic capability inventory

This inventory describes six existing Society Lab commands. It is declarative metadata, not an execution interface or permission system.

The machine-readable contract is `tools/capabilities.yml`, validated by `schemas/tool-capabilities.schema.json` and `tests/test_diagnostic_capabilities.py`.

## Interpretation

- **Canonical mutation** means changing a Society Lab registry, graph, source record, dossier, synthesis or other canonical project data. All six commands declare none.
- **Filesystem output** is separate from canonical mutation. Graph reconciliation and source-impact tracing can write JSON reports only when an explicit `--json-output PATH` is supplied.
- **Environment output** is also separate: synthesis freshness appends its Markdown report to `GITHUB_STEP_SUMMARY` when that variable is present.
- **Git access** is local repository-history access. These commands do not call remote services.
- **Failure reporting** preserves command diagnostics and non-zero exit status. None currently guarantees a partial structured report when an error interrupts processing; the manifest states this explicitly rather than implying normalized partial results.
- **Known exception for synthesis freshness:** some failures are not normalized by the command's `try` block. Registry read/YAML errors, synthesis file I/O errors, Git subprocess failures and summary-file write failures can produce a Python traceback on stderr and process exit code 1. Metadata/front-matter errors and missing related files handled by `main()` return 2. This documents current behaviour; it does not imply those failure paths have been runtime-tested.
- Exit codes and options are documented from static source inspection. This contract test checks structure and file existence, not runtime behaviour.

## Commands

| Command | Default output | Conditional output | Failure status |
|---|---|---|---|
| `ingestion-candidate-preflight` | JSON on stdout | None | argparse/data errors: 2 |
| `graph-reconciliation` | Markdown on stdout | JSON file via `--json-output` | argparse/Git/data errors: 2 |
| `registry-validation` | Success summary on stdout | Diagnostics on stderr | validation errors: 1 |
| `synthesis-freshness` | Markdown on stdout | Appends to `GITHUB_STEP_SUMMARY` | metadata/front-matter errors and missing related files: 2; unnormalized filesystem/Git/summary-write failures: 1 with traceback |
| `synthesis-validation` | Summary and warnings on stdout | None | validation errors: 1 |
| `source-impact-trace` | Markdown on stdout | JSON file via `--json-output` | argparse/Git/data errors: 2 |

Existing workflows remain authoritative for command invocation and validation order. This inventory does not add a runtime, wrapper, remote orchestration, or cross-project dependency.
