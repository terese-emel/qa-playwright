#!/usr/bin/env python3
"""Requirement-to-test traceability checker (not source-code line coverage)."""
import argparse
import json
import sys
from pathlib import Path
import xml.etree.ElementTree as ET


def check(data, junit_path=None):
    requirements = data.get("requirements", [])
    cases = data.get("test_cases", [])
    issues = []
    req_ids = [r.get("id") for r in requirements]
    case_ids = [c.get("id") for c in cases]
    for kind, ids in (("requirement", req_ids), ("test case", case_ids)):
        if any(not isinstance(i, str) or not i.strip() for i in ids):
            issues.append(f"Invalid or missing {kind} ID")
        if len(ids) != len(set(ids)):
            issues.append(f"Duplicate {kind} IDs")
    known = set(req_ids)
    covered = set()
    for c in cases:
        links = c.get("requirements", [])
        if not isinstance(links, list) or not links:
            issues.append(f"Test {c.get('id', '?')} has no requirement links")
            continue
        for link in links:
            if link not in known:
                issues.append(f"Test {c.get('id', '?')} references unknown requirement {link}")
            else:
                covered.add(link)
    uncovered = sorted(known - covered)
    required = [r.get("id") for r in requirements if r.get("required", True)]
    missing_required = sorted(set(required) - covered)
    percent = round(100 * len(covered) / len(known), 2) if known else None
    if not requirements:
        issues.append("No requirements provided; coverage cannot be calculated")
    if missing_required:
        issues.append("Required requirements without tests: " + ", ".join(missing_required))
    execution_verified = False
    execution_issues = []
    if junit_path:
        try:
            observed = {}
            junit_files = []
            for path in junit_path:
                if path.is_dir():
                    junit_files.extend(sorted(path.rglob("*.xml")))
                elif path.is_file():
                    junit_files.append(path)
            for report in junit_files:
                root = ET.parse(report).getroot()
                for junit_case in root.iter("testcase"):
                    name = (junit_case.get("name") or "").strip()
                    for test_id in (case.get("id", "") for case in cases):
                        if test_id and test_id in name.split():
                            observed[test_id] = junit_case
            missing_execution = [case.get("id", "?") for case in cases if case.get("id", "") not in observed]
            required_ids = {case.get("id", "") for case in cases}
            unsuccessful = [
                test_id for test_id in sorted(required_ids)
                if test_id in observed and (
                    observed[test_id].find("failure") is not None
                    or observed[test_id].find("error") is not None
                    or observed[test_id].find("skipped") is not None
                )
            ]
            execution_issues = [
                "Test cases not found in JUnit results: " + ", ".join(missing_execution)
            ] if missing_execution else []
            if unsuccessful:
                execution_issues.append("Test cases did not pass: " + ", ".join(sorted(unsuccessful)))
            execution_verified = not execution_issues
        except (OSError, ET.ParseError) as exc:
            execution_issues = [f"Invalid JUnit report: {exc}"]
    issues.extend(execution_issues)
    return {"metric": "requirement_traceability_coverage", "coverage_type": "declared_links",
            "execution_verified": execution_verified, "coverage_percent": percent,
            "requirements_total": len(known), "requirements_covered": len(covered),
            "test_cases_total": len(cases), "uncovered_requirements": uncovered,
            "issues": issues, "passed": not issues,
            "note": "Declared links are checked against the manifest. When --junit is supplied, test-case IDs are also checked against executed JUnit names."}


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--manifest", default="coverage/manifest.json")
    p.add_argument("--output", default="coverage/report.json")
    p.add_argument("--junit", type=Path, action="append", help="Optional JUnit report or directory; repeat for multiple shards")
    args = p.parse_args()
    try:
        data = json.loads(Path(args.manifest).read_text(encoding="utf-8"))
        if not isinstance(data, dict) or not isinstance(data.get("requirements"), list) or not isinstance(data.get("test_cases"), list):
            raise ValueError("Manifest must contain requirements and test_cases arrays")
        result = check(data, args.junit)
    except (OSError, ValueError, TypeError) as exc:
        result = {"passed": False, "issues": [f"Invalid coverage manifest: {exc}"]}
    target = Path(args.output)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))
    return 0 if result["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
