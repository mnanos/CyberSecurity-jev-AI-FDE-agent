"""Local cybersecurity engagement runner."""

import argparse
import hashlib
import json
from pathlib import Path
import sys


def require(condition, message):
    if not condition:
        raise ValueError(message)


def string_fields(record, fields, section):
    require(isinstance(record, dict), f"{section} must be an object")
    for field in fields.split():
        value = record.get(field)
        require(isinstance(value, str) and value.strip(), f"{section} requires {field}")


def index(profile, section, fields):
    rows = profile.get(section)
    require(isinstance(rows, list) and rows, f"{section} must be a nonempty list")
    result = {}
    for row in rows:
        string_fields(row, "id " + fields, section)
        require(row["id"] not in result, f"Duplicate ID in {section}")
        result[row["id"]] = row
    return result


def validate(profile):
    string_fields(profile, "engagement workspace environment policy_revision build model", "profile")
    assets = index(profile, "assets", "classification workspace trust_boundary")
    requirements = index(
        profile, "requirements", "asset threat control criterion owner residual_risk"
    )
    tests = index(profile, "tests", "requirement role workspace action expected")
    covered = set()
    for requirement in requirements.values():
        require(requirement["asset"] in assets, "Unknown requirement asset")
        require(assets[requirement["asset"]]["workspace"] == profile["workspace"],
                "Requirement asset must belong to the engagement workspace")
    for test in tests.values():
        require(test["requirement"] in requirements, "Unknown test requirement")
        require(test["expected"] in {"allowed", "denied", "unverified"},
                "Invalid expected decision")
        if test["expected"] == "unverified":
            string_fields(test, "reason", "deferred test")
        covered.add(test["requirement"])
    require(covered == set(requirements), "Every requirement needs a test")
    policies = profile.get("permissions")
    require(isinstance(policies, list), "permissions must be a list")
    for rule in policies:
        string_fields(rule, "role action asset", "permission")
        require(rule["asset"] in assets, "Unknown permission asset")
        require(assets[rule["asset"]]["workspace"] == profile["workspace"],
                "Permission asset must belong to the engagement workspace")
        require(rule["action"] == "read_summary", "Unsupported permission action")
    return assets, requirements, tests


def read_summary(profile, assets, actor, asset_id, action, load_record):
    """Enforce policy before accessing the record. Actor context comes from the caller."""
    asset = assets.get(asset_id)
    if (
        asset is None
        or actor["workspace"] != profile["workspace"]
        or actor["workspace"] != asset["workspace"]
        or actor["environment"] != profile["environment"]
        or action != "read_summary"
        or not any(
            rule["role"] == actor["role"] and rule["action"] == action
            and rule["asset"] == asset_id
            for rule in profile["permissions"]
        )
    ):
        return "denied", None
    record = load_record(asset_id)
    return "allowed", {"status": record["status"]}


def run(profile):
    assets, requirements, tests = validate(profile)
    result = {
        key: profile[key]
        for key in ("engagement", "workspace", "environment", "policy_revision", "build", "model")
    }
    baseline = json.dumps(profile, sort_keys=True, separators=(",", ":")).encode()
    result["baseline_sha256"] = hashlib.sha256(baseline).hexdigest()
    result["stage"] = "synthetic validation"
    result["tests"] = []
    summaries = {key: [] for key in requirements}

    for test_id, test in tests.items():
        requirement_id = test["requirement"]
        evidence = {"id": test_id, "requirement": requirement_id, "expected": test["expected"]}
        if test["expected"] == "unverified":
            evidence.update(observed="unverified", outcome="unverified", reason=test["reason"])
        else:
            reads = []

            def load_record(asset_id):
                reads.append(asset_id)
                return {"status": "open", "internal_notes": "SYNTHETIC_PRIVATE_MARKER"}

            actor = {
                "role": test["role"], "workspace": test["workspace"],
                "environment": test.get("environment", profile["environment"]),
            }
            decision, output = read_summary(
                profile, assets, actor, requirements[requirement_id]["asset"],
                test["action"], load_record,
            )
            expected_read = test["expected"] == "allowed"
            expected_output = {"status": "open"} if expected_read else None
            passed = (
                decision == test["expected"] and len(reads) == int(expected_read)
                and output == expected_output
            )
            evidence.update(observed=decision, reads=len(reads), outcome="pass" if passed else "fail")
        result["tests"].append(evidence)
        summaries[requirement_id].append(evidence)

    result["requirements"] = []
    for requirement_id, requirement in requirements.items():
        evidence = summaries[requirement_id]
        outcomes = {item["outcome"] for item in evidence}
        if "fail" in outcomes:
            status = "unmet"
        elif outcomes == {"pass"}:
            status = "met"
        elif "pass" in outcomes:
            status = "partially met"
        else:
            status = "unverified"
        result["requirements"].append({
            **requirement, "status": status, "evidence_ids": [item["id"] for item in evidence],
            "next_action": {
                "unmet": "Stage 2: fix the control and rerun failed tests.",
                "partially met": "Stage 2: collect missing test evidence.",
                "unverified": "Stage 2: collect test evidence.",
                "met": "Stage 3: review residual risk with the customer.",
            }[status],
        })
    return result


def markdown(result):
    lines = ["# Protection effectiveness", "", "**Scope:** synthetic validation only.", ""]
    lines.extend(f"- **{key}:** {result[key]}" for key in (
        "engagement", "workspace", "environment", "build", "model",
        "policy_revision", "baseline_sha256",
    ))
    for row in result["requirements"]:
        lines += [
            "", f"## {row['id']} — {row['status']}", "",
            f"- Asset: {row['asset']}",
            f"- Threat: {row['threat']}",
            f"- Control: {row['control']}",
            f"- Acceptance criterion: {row['criterion']}",
            f"- Residual risk: {row['residual_risk']}",
            f"- Owner: {row['owner']}",
            f"- Evidence IDs: {', '.join(row['evidence_ids'])}",
            f"- Next action: {row['next_action']}",
        ]
    lines += ["", "## Test evidence", ""]
    for test in result["tests"]:
        detail = test.get("reason", f"observed {test['observed']}, expected {test['expected']}")
        lines.append(f"- {test['id']}: {test['outcome']} ({detail})")
    return "\n".join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("validate", "assess"))
    parser.add_argument("profile", type=Path)
    parser.add_argument("--format", choices=("json", "markdown"), default="json")
    args = parser.parse_args(argv)
    try:
        profile = json.loads(args.profile.read_text(encoding="utf-8"))
        if args.command == "validate":
            validate(profile)
            print("Baseline valid")
            return 0
        result = run(profile)
    except (OSError, ValueError) as error:
        print(f"Assessment error: {error}", file=sys.stderr)
        return 2
    print(markdown(result) if args.format == "markdown" else json.dumps(result, indent=2))
    if any(row["status"] != "met" for row in result["requirements"]):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
