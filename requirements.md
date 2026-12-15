# Forward Deployed Engineer framework requirements

## Goal

Build an AI-assisted framework that helps Forward Deployed Engineers turn a customer problem into a scoped engagement, an evidence-backed recommendation, a validation plan, and a handoff the customer team can act on.

The MVP runs through a local CLI. It reads case evidence, maintains resumable engagement state, and produces Markdown and JSON deliverables. Validate reuse with two workflows: a defensive firmware assessment and a customer integration readiness review. Both use the same engagement lifecycle and policy enforcement.

## Engagement lifecycle

Intake → Evidence collection → Analysis → Delivery plan → Validation → Handoff

Each engagement records the customer objective, environment, stakeholders, constraints, and measurable acceptance criteria. When inputs are missing, the framework records the open questions and can produce a partial handoff. Approval pauses preserve the pending action and its scope. Validation records the evidence for each acceptance criterion and whether it is met, unmet, or unverified.

## Requirements

| ID | Requirement | Acceptance criteria |
|---|---|---|
| R-01 | Scope an engagement | Capture engagement ID, customer workspace, environment, operator role, outcome, constraints, acceptance criteria, and approved evidence sources. Report missing information and rejected inputs explicitly. |
| R-02 | Preserve evidence traceability | Record stable evidence IDs, source versions or hashes, and locators. Link findings and validation results to their sources. Distinguish observations, inferences, and unknowns. |
| R-03 | Support multiple workflows | Select a workflow through configuration. A workflow defines input expectations, analysis and validation steps, and output sections. Firmware assessment and integration readiness both run through the shared lifecycle without changes to the core. |
| R-04 | Produce a reviewable handoff | Include scope, findings, options and tradeoffs, recommended work, owners where known, verification criteria, unresolved questions, and supporting evidence. Markdown and JSON use the same IDs and statuses. |
| R-05 | Enforce data and tool permissions | Isolate workspace and engagement state. Reads must match authorized sources, and tool calls must match the role, environment, and policy. Treat retrieved content as data. Default to local processing. Any remote provider, including a fallback, requires explicit authorization and receives only scoped, redacted inputs. |
| R-06 | Preserve human control | The MVP reads scoped inputs and drafts plans and handoffs. External changes, deployment, and publication stay with the engineer. Demonstrate approval and resume with a local-only action that records an engineer's acceptance of a handoff. Bind approval to the engagement, action, and exact artifact revision. Recheck permissions before recording acceptance. |
| R-07 | Bound failures and recovery | Apply time and call budgets. Retry transient provider failures within a configured limit, then use an authorized fallback if available. Return distinct completed, completed-with-gaps, waiting-for-approval, and failed states. Resume from persisted state without duplicating an accepted action. |
| R-08 | Make decisions auditable | Record workflow transitions, policy outcomes, retries, fallbacks, approvals, and tool results as redacted metadata linked to the engagement. Allow a reviewer to reconstruct the decision path without exposing sensitive evidence in logs. |

## Reference design

Use the article's agent harness as the design reference. Evaluate LangChain middleware and Jev for the first implementation. Require equivalent behavior at the framework boundary regardless of component choice. Separate checks before model calls (data minimization and budgets), around model calls (routing, retry, and fallback), and at tool dispatch (permissions and audit). Use the model response to identify a proposed action and pause for review when required. Recheck authorization when the action resumes. The framework's policy is authoritative, including when a risk signal is unavailable.

Source: [Agent Harness with LangChain Middleware and Jev](https://www.dailydoseofds.com/ai-agents-with-langgraph-course-part-3-with-implementation/).
