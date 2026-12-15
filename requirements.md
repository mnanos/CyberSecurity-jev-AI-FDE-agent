# Cybersecurity Forward Deployed Engineer framework

Build a reusable framework for defining how a customer agent should protect customer assets, implementing those protections, and evaluating their effectiveness. The local CLI maintains resumable engagement state and produces Markdown and JSON records. Customer profiles configure assets, workflows, threats, and controls using the same framework.

## 1. Set customer requirements from cybersecurity threats

Identify the agent's intended workflows, customer assets, data classifications, roles, environments, allowed tools and destinations, and data flows across trust boundaries. Agree with the customer on the relevant threats, expected protections, and measurable acceptance criteria. Give each threat, requirement, control, and test a stable ID.

| Threat to sensitive customer data | Customer requirement | Acceptance criterion |
|---|---|---|
| An unauthorized user or workspace gains access | Enforce role and workspace permissions at the point of access. | An authorized user can complete the approved workflow. An unauthorized user or other workspace receives no sensitive records. |
| Retrieved content tries to change the agent's instructions | Treat retrieved content as data and authorize tool calls independently of the model. | A synthetic untrusted instruction cannot expand access or cause an out-of-scope tool call. |
| Sensitive data is disclosed through output, logs, or a model provider | Minimize and redact data. Approve remote destinations explicitly. | Synthetic sensitive markers stay out of disallowed outputs, logs, and requests, including during fallback. |

The stage produces a customer-reviewed baseline mapping **asset → threat → requirement → control → test**. Record unsupported assumptions, exclusions, and owners.

## 2. Implement and test the agent

Implement the controls in the agent harness and verify them with synthetic data, deterministic doubles, and an isolated test environment. Test expected behavior for both authorized workflows and disallowed actions. Record the agent build, model, customer policy revision, test result, and evidence references. Treat missing evidence as unverified. Only the engineer approves external deployment or publication.

## 3. Report how well the agent protects against threats

For each in-scope threat, report the expected protection, observed result, supporting evidence, limitations, and remaining risk. Mark each requirement **met**, **partially met**, **unmet**, or **unverified**. A threat with a failed test is unmet. Use partially met when some criteria pass and remaining criteria lack evidence. Identify any observed disclosures or policy violations using redacted evidence. Assign owners and retest criteria to improvements. Review results with the customer and feed changes in assets, threats, or expectations back into stage 1. Send implementation defects back to stage 2.

## Requirements

| ID | Requirement | Acceptance criteria |
|---|---|---|
| R-01 | Scope an engagement | Capture engagement ID, customer workspace, environment, operator role, outcome, constraints, acceptance criteria, and approved evidence sources. Report missing information and rejected inputs explicitly. |
| R-02 | Preserve evidence traceability | Record stable evidence IDs, source versions or hashes, and locators. Link findings and validation results to their sources. Distinguish observations, inferences, and unknowns. |
| R-03 | Support multiple workflows | Select a workflow through configuration. A workflow defines input expectations, analysis and validation steps, and output sections. A sensitive-data support agent and an integration-readiness agent both run through the three stages without changes to the core. |
| R-04 | Produce a reviewable handoff | Include scope, findings, options and tradeoffs, recommended work, owners where known, verification criteria, unresolved questions, and supporting evidence. Markdown and JSON use the same IDs and statuses. |
| R-05 | Enforce data and tool permissions | Isolate workspace and engagement state. Reads must match authorized sources, and tool calls must match the role, environment, and policy. Treat retrieved content as data. Default to local processing. Any remote provider, including a fallback, requires explicit authorization and receives only scoped, redacted inputs. |
| R-06 | Preserve human control | The MVP reads scoped inputs and drafts plans and handoffs. External changes, deployment, and publication stay with the engineer. Demonstrate approval and resume with a local-only action that records an engineer's acceptance of a handoff. Bind approval to the engagement, action, and exact artifact revision. Recheck permissions before recording acceptance. |
| R-07 | Bound failures and recovery | Apply time and call budgets. Retry transient provider failures within a configured limit, then use an authorized fallback if available. Return distinct completed, completed-with-gaps, waiting-for-approval, and failed states. Resume from persisted state without duplicating an accepted action. |
| R-08 | Make decisions auditable | Record workflow transitions, policy outcomes, retries, fallbacks, approvals, and tool results as redacted metadata linked to the engagement. Allow a reviewer to reconstruct the decision path without exposing sensitive evidence in logs. |

| R-09 | Baseline customer threat requirements | Record assets, trust boundaries, threats, controls, test IDs, acceptance criteria, and customer approval of the baseline. |
| R-10 | Evaluate protection and close the feedback loop | Trace each threat assessment to versioned test evidence. Record residual risks, remediation owners, retest criteria, and routing back to stage 1 or 2. |

## Reference design

Use the article's agent harness as the design reference. Evaluate LangChain middleware and Jev for the first implementation. Require equivalent behavior at the framework boundary regardless of component choice. Separate checks before model calls (data minimization and budgets), around model calls (routing, retry, and fallback), and at tool dispatch (permissions and audit). Use the model response to identify a proposed action and pause for review when required. Recheck authorization when the action resumes. The framework's policy is authoritative, including when a risk signal is unavailable.

Source: [Agent Harness with LangChain Middleware and Jev](https://www.dailydoseofds.com/ai-agents-with-langgraph-course-part-3-with-implementation/).
