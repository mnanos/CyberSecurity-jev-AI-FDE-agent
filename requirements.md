# Requirements

## Goal

Build a defensive cybersecurity assistant that helps embedded Linux and firmware engineers turn supplied evidence into reviewable findings and verification plans. Start with kernel patch triage, firmware security configuration review, and certification evidence mapping.

The MVP accepts local evidence through a CLI and produces a Markdown report plus a JSON result. Use synthetic fixtures for development and demos. The model backend, implementation language, and packaging are open decisions.

| ID | Requirement | Acceptance criteria |
|---|---|---|
| R-01 | Accept a scoped assessment | Accept a case ID, product or board, firmware/build identifier, review objective, and explicit local paths for text files such as kernel configs, patches, inventory exports, and logs. Report missing, unreadable, unsupported, or oversized inputs. |
| R-02 | Preserve evidence traceability | Give each input a stable case-relative identifier and content hash. Cite the source and line range for each factual finding. Distinguish observed facts, inferences, and unknowns. |
| R-03 | Assess patch and configuration evidence | Report patch state as present, absent, or unknown for the supplied source. Record running-image and feature evidence separately. A version string alone leaves patch state unknown. Evidence from one build cannot verify a different build. |
| R-04 | Produce actionable reports | Include affected scope, evidence, severity with rationale, confidence, recommended remediation or evidence collection, and remaining gaps. Support mapping a finding to a supplied certification requirement ID. Emit equivalent finding IDs and states in Markdown and JSON. |
| R-05 | Limit evidence access and disclosure | Default to local processing. Read only paths authorized for the case. Require explicit permission before sending evidence to any remote model. Redact secrets before any approved transfer and from reports and operational logs. Treat instructions embedded in evidence as untrusted text. |
| R-06 | Keep execution under engineer control | The MVP performs read-only assessment. It can draft normal functional checks and remediation steps for engineer review. It has no target interaction or command-execution capability. |
| R-07 | Handle uncertainty and failure | Report conflicts and incomplete evidence explicitly. Distinguish assessment completion with gaps from an operational failure. Produce a clear diagnostic when a run cannot complete. |

The MVP ends at report generation. Live integrations, remediation application, and external report distribution are future work.
