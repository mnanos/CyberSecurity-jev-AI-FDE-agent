# Implementation tasks

See [requirements.md](requirements.md) and [testing.md](testing.md). Complete tasks in order through T-04, then finish the reporting and release checks.

| ID | Task | Requirements | Done when |
|---|---|---|---|
| T-01 | Define the CLI arguments, input manifest, finding schema, status values, and exit statuses. Capture the local model strategy and any opt-in remote backend design. | R-01, R-04, R-07 | Reviewers can validate an example manifest and JSON result. |
| T-02 | Implement file validation and ingestion, evidence hashing, line numbering, secret redaction, and access restrictions. Add synthetic evidence fixtures. | R-01, R-02, R-05 | Valid inputs get references. Invalid paths and oversized inputs get clear diagnostics. |
| T-03 | Implement source patch triage, separate runtime/build evidence and feature evidence, and certification requirement mapping. | R-02, R-03, R-04, R-07 | The synthetic cases produce traceable results, including unknown and conflicting states. |
| T-04 | Wire the CLI to the analysis pipeline. Constrain it to read-only case inputs and enforce local-by-default processing. If a remote backend is provided, gate it before any evidence transfer. | R-05, R-06, R-07 | Embedded instructions cannot expand scope, trigger commands, or transmit case data. |
| T-05 | Generate Markdown and JSON reports from the same validated findings. Document the status and confidence conventions in CLI help or usage docs. | R-02, R-04, R-07 | Both formats agree on finding IDs and states. Each claim can be traced to supplied evidence. |
| T-06 | Automate the test matrix and run the complete workflow on synthetic cases. Have a firmware engineer review one sample report. | R-01–R-07 | The release gate in [testing.md](testing.md) passes and the sample report review is recorded. |
