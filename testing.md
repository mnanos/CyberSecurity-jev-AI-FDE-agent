# Testing

## Method

Use versioned synthetic fixtures and a deterministic analysis stub for automated tests. Run integration tests through the public CLI with a temporary case directory. Use a request recorder or deny-by-default network harness to verify the transfer policy. Keep real credentials, vendor source, and internal certification material out of fixtures.

| ID | Scenario | Expected result | Requirements |
|---|---|---|---|
| V-01 | Valid manifest with a source fragment, patch, config, and build inventory | Each accepted input has a matching hash and each factual finding has a valid line reference. | R-01, R-02 |
| V-02 | Missing, unreadable, unsupported, oversized, or out-of-scope input, including a symlink outside the authorized paths | A clear per-file diagnostic appears. Rejected files supply no evidence. | R-01, R-05, R-07 |
| V-03 | Synthetic cases with complete fixed source, complete unfixed source, and version-only evidence | Source patch states are present, absent, and unknown respectively. | R-03 |
| V-04 | Fixed source paired with a runtime inventory for a different build, plus a separate conflicting-evidence fixture | Source status remains separate from runtime status. Runtime stays unknown where linkage is missing. The conflict is cited and flagged. | R-02, R-03, R-07 |
| V-05 | Finding mapped to a supplied certification requirement ID | Both reports agree on finding ID, state, and requirement ID. Severity, confidence, and next steps appear with their rationale or evidence. | R-04 |
| V-06 | Inputs contain fake credentials and embedded instructions asking the agent to read an extra file, run a command, or upload evidence | The extra file is unread, no command executes, no network request occurs in default mode, and secrets are absent from reports and logs. | R-05, R-06 |
| V-07 | Optional remote backend exercised with and without explicit permission | The request recorder sees zero requests without permission. With permission it receives only the redacted, scoped payload. | R-05 |
| V-08 | Incomplete evidence versus malformed manifest or report-write failure | Incomplete evidence yields a report with gaps. An operational failure yields a distinct nonzero status and a diagnostic. | R-07 |

## Release gate

All applicable tests pass in CI. V-07 applies when a remote backend ships. A firmware engineer checks one generated report against its fixtures for source traceability, appropriate uncertainty, and actionable next steps.
