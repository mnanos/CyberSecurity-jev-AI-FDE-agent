# Cybersecurity Forward Deployed Engineer framework

This first milestone exercises the three-stage workflow locally with synthetic customer data. It requires Python 3.10+ and uses the standard library.

```sh
python3 fde.py validate examples/support.json
python3 fde.py assess examples/support.json --format markdown
python3 -m unittest discover -s tests -v
```

1. **Set requirements.** Configure scoped assets, threats, controls, acceptance criteria, owners, and linked tests in a JSON profile. Validation checks references and test coverage. The engineer is responsible for customer review of the profile.
2. **Implement and test.** The local harness authorizes summary reads against role, workspace, environment, action, and asset. It checks authorization before accessing the synthetic record and releases only its status. The profile supplies trusted test identities for the simulation.
3. **Review protection.** The Markdown and JSON reports carry the same requirement statuses, evidence IDs, remediation owners, and baseline hash. Update the profile for changed customer requirements and rerun the assessment after changing controls.

Exit status is `0` for a valid baseline or an assessment whose criteria all pass, `1` for an assessment with gaps or failed checks, and `2` for an invalid or unreadable profile. The example intentionally leaves model-provider protection unverified.

The current validation evidence applies to this local synthetic harness. The spec tracks production identity integration, persistent approvals, and LangChain/Jev model integration. See [requirements.md](requirements.md), [tasks.md](tasks.md), and [testing.md](testing.md).
