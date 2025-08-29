import json

import pandas as pd


def parse_codeql_sarif(sarif_path: str) -> pd.DataFrame:
    with open(sarif_path, "r", encoding="utf-8") as f:
        sarif_data = json.load(f)

    run = sarif_data["runs"][0]
    rules = {rule["id"]: rule for rule in run["tool"]["driver"]["rules"]}

    rows = []

    for result in run["results"]:
        rule_id = result.get("ruleId", "")
        message = result.get("message", {}).get("text", "")

        # rule details from 'rules'
        rule = rules.get(rule_id, {})
        name = rule.get("name", "")
        shortDescription = rule.get("shortDescription", {}).get("text", "")
        fullDescription = rule.get("fullDescription", {}).get("text", "")
        properties = rule.get("properties", {})
        tags = properties.get("tags", [])
        precision = properties.get("precision", "warning")
        level = rule.get("defaultConfiguration", {}).get("level", "warning")
        kind = properties.get("kind", "")
        problem_severity = properties.get("problem.severity", "")
        security_severity = properties.get("security-severity", "")
        sub_severity = properties.get("sub-severity", "")

        # locations
        location = result.get("locations", [{}])[0]
        file_uri = location["physicalLocation"]["artifactLocation"]["uri"]
        region = location.get("physicalLocation", {}).get("region", {})
        start_line = region.get("startLine", None)
        end_line = region.get("endLine", start_line)

        row = {
            "file": file_uri,
            "line_range": [num for num in range(start_line, end_line + 1)],
            "rule_id": rule_id,
            "name": name,
            "message": message,
            "shortDescription": shortDescription,
            "fullDescription": fullDescription,
            "tags": tags,
            "precision": precision,
            "level": level,
            "kind": kind,
            "problem_severity": problem_severity,
            "security_severity": security_severity,
            "sub_severity": sub_severity,
        }
        rows.append(row)

    df = pd.DataFrame(rows)

    return df
