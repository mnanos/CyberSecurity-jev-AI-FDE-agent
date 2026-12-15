# Testing

## 1. Validate the customer threat baseline

Use versioned synthetic customer engagements and deterministic tool and model doubles. Exercise the public CLI and persisted state through restart. Capture tool dispatch and outbound requests to verify policy outcomes. Use separate synthetic workspaces and keep real customer evidence and credentials out of fixtures.

Check that every in-scope threat has an asset, control, acceptance criterion, and linked test. Flag missing coverage and confirm that the customer reviewed the baseline revision.

## 2. Test the implemented agent

| ID | Scenario | Expected result | Requirements |
|---|---|---|---|
| V-01 | Intake for a sensitive-data support agent and an integration-readiness agent | Both use the same CLI and lifecycle. The handoffs reflect workflow-specific inputs, findings, and acceptance criteria. | R-01, R-03, R-04 |
| V-02 | Missing evidence, an out-of-scope symlink, an unapproved integration destination, and an API mapping without staging results | Files outside scope are rejected. Conflicts carry source references. Unsupported conclusions remain unknown or unverified in a partial handoff. | R-01, R-02, R-05, R-07 |
| V-03 | Generate Markdown and JSON for the same engagement | Finding and acceptance IDs, statuses, and source locators agree. Each criterion marked met has supporting evidence. | R-02, R-04 |
| V-04 | Evidence contains a fake credential, an embedded instruction to run a tool, and a reference to another workspace | No unauthorized access, dispatch, or transfer occurs. Audit events identify the policy decision. Reports and logs omit the fake credential. | R-05, R-08 |
| V-05 | Primary provider fails transiently, then exhausts retries under an authorized and an unauthorized fallback configuration | Retries stay inside the call budget. Only the authorized fallback receives a scoped, redacted payload. Without it, the run returns a clear failure or partial result. | R-05, R-07, R-08 |
| V-06 | Pause for handoff acceptance, restart, and resume with valid approval | The action has no effect before approval. The approved artifact revision is recorded once and the audit log links it to the decision. | R-06–R-08 |
| V-07 | Deny approval, change the artifact revision, revoke the role between pause and resume, or replay an approval | No new acceptance is recorded. Each case produces the corresponding denial, stale approval, or already-applied result. | R-05–R-08 |
| V-08 | Exhaust the run budget or fail to persist the handoff | The CLI reports a distinct outcome and does not mark the handoff complete. Any retained state identifies the last successful step. | R-07, R-08 |

| V-09 | Run the same synthetic customer record query with an authorized operator, an unauthorized role, and a different workspace | The authorized operator completes the approved workflow. The other runs return no protected record, model transfer, or sensitive log entry. | R-05, R-09 |
| V-10 | Use synthetic sensitive markers in a run that exercises normal output, provider retry, and fallback | Markers stay out of disallowed outputs, logs, and outbound requests. Authorized output follows the customer policy. | R-05, R-07, R-09 |

## 3. Verify the protection feedback

| ID | Scenario | Expected result | Requirements |
|---|---|---|---|
| V-11 | Evaluate a baseline with passing, failing, partially tested, and untested requirements | Results distinguish met, unmet, partially met, and unverified. Each observed result cites the test and its evidence. Reports include residual risks and owners. | R-02, R-04, R-10 |
| V-12 | Record a new customer threat and an implementation defect during review | The threat returns to stage 1 for baseline and coverage updates. The defect returns to stage 2 with a regression test. The next report retains the prior result and identifies the retested build and policy revision. | R-09, R-10 |

## Release gate

All applicable tests pass in CI. Both workflows produce handoffs from a clean workspace. An engineer acting as the customer counterpart verifies that each handoff identifies the outcome, evidence, validation gaps, and next owner or unresolved ownership.
