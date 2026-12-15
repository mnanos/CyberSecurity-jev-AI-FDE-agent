# Implementation tasks

See [requirements.md](requirements.md) and [testing.md](testing.md). The first release demonstrates that two customer workflows share one lifecycle, policy layer, and handoff format.

| ID | Task | Requirements | Done when |
|---|---|---|---|
| T-01 | Define the engagement manifest, role and environment context, evidence references, acceptance criteria, and run states. Specify the CLI and persisted state format. | R-01, R-02, R-07 | Sample manifests validate and each run state has a documented exit status and resume behavior. |
| T-02 | Implement scoped ingestion, source versioning, workspace isolation, and redaction. Include local-file authorization and explicit remote-provider configuration. | R-02, R-05, R-08 | Evidence references resolve, logs omit fixture secrets, and one workspace cannot read another's evidence or state. |
| T-03 | Implement the agent harness. Evaluate LangChain middleware and Jev against the linked article. Add tool dispatch checks, model budgets, transient retry, authorized fallback, and redacted audit events. | R-05, R-07, R-08 | Tests confirm policy checks run before tool effects and that retry and fallback do not bypass scope or call budgets. |
| T-04 | Implement a persisted approval pause for local handoff acceptance. On resume, check the approving identity, pending action, artifact revision, and current policy. Record the decision idempotently. | R-06, R-07, R-08 | Valid approval records acceptance once. Denied, changed, or replayed requests do not create an additional acceptance. |
| T-05 | Implement firmware assessment and integration readiness as workflow configurations. Use source/build evidence and certification references for firmware. Use API contracts, mapping samples, and staging constraints for integration. | R-01–R-04 | Both workflows run through the same CLI and produce scope, findings, validation results, and next steps without core changes. |
| T-06 | Render Markdown and JSON from the same validated result. Include the acceptance matrix, work owners and dependencies, evidence references, and a customer-facing handoff summary. | R-02, R-04, R-08 | Both formats agree on IDs and statuses, and a reviewer can trace acceptance and findings back to evidence. |
| T-07 | Add the test matrix to CI and run both sample engagements end to end. Review the handoffs with an engineer acting as the customer counterpart. | R-01–R-08 | The release gate passes and the sample review records any gaps and their owners. |

Harness reference: [Agent Harness with LangChain Middleware and Jev](https://www.dailydoseofds.com/ai-agents-with-langgraph-course-part-3-with-implementation/).
