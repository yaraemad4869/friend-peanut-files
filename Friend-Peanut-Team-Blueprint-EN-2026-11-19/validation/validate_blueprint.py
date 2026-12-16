"""Read-only consistency checks for the portable Friend Peanut design pack.

Run from any directory: python validation/validate_blueprint.py
Uses the Python standard library only. Does not connect to a database or network.
"""
from pathlib import Path
import csv
import hashlib
import json
import re
import sys
import xml.etree.ElementTree as ET
from html.parser import HTMLParser

ROOT = Path(__file__).resolve().parents[1]

def read_json(relative):
    return json.loads((ROOT / relative).read_text(encoding="utf-8"))

def require(condition, message):
    if not condition:
        raise ValueError(message)

def main():
    model = read_json("contracts/blueprint-model.json")
    features = read_json("contracts/feature-registry.json")
    require(model["features"] == features, "Feature registry differs from blueprint model")
    ids = {feature["id"] for feature in features}
    require(len(features) == len(ids) == 128, "Expected exactly 128 unique source features")
    backend_team, frontend_team = {"Mayar", "Yara", "Emad"}, {"Ayman", "Shahanda"}
    api = read_json("contracts/openapi.v1.json")
    api_ids = {}
    for route, methods in api["paths"].items():
        for method, operation in methods.items():
            if method not in {"get", "post", "put", "patch", "delete", "head", "options"}:
                continue
            operation_id = operation["operationId"]
            require(operation_id not in api_ids, f"Duplicate operationId {operation_id}")
            api_ids[operation_id] = (method, route)
    require(set(api_ids) == {operation["id"] for operation in model["operations"]}, "API operation lists differ")
    for operation in model["operations"]:
        require(api_ids[operation["id"]] == (operation["method"], operation["path"]), "API method/path mismatch")
    with (ROOT / "planning/FEATURE_SPRINT_MATRIX.csv").open(encoding="utf-8-sig", newline="") as handle:
        matrix = list(csv.DictReader(handle))
    require(len(matrix) == 128, "Sprint matrix must contain 128 rows")
    matrix_by_id = {row["feature"]: row for row in matrix}
    require(set(matrix_by_id) == ids, "Matrix feature ids differ")
    with (ROOT / "structures/FILE_MANIFEST.csv").open(encoding="utf-8-sig", newline="") as handle:
        files = list(csv.DictReader(handle))
    paths = {row["path"] for row in files}
    require(len(paths) == len(files), "Duplicate file ownership entries")
    sprint_ids = {sprint[0] for sprint in model["sprints"]}
    require(len(sprint_ids) == 10, "Expected ten logical sprints")
    for feature in features:
        feature_id = feature["id"]
        require(feature["backendOwner"] in backend_team, "Unknown backend owner")
        require(feature["frontendOwner"] in frontend_team, "Unknown Flutter owner")
        require(feature["backendReviewer"] in backend_team and feature["backendReviewer"] != feature["backendOwner"], "Invalid backend review assignment")
        require(feature["frontendReviewer"] in frontend_team and feature["frontendReviewer"] != feature["frontendOwner"], "Invalid Flutter review assignment")
        require(feature["sprint"] in sprint_ids, "Unknown sprint")
        row = matrix_by_id[feature_id]
        for column, field in [("sprint", "sprint"), ("flutter_owner", "frontendOwner"), ("flutter_reviewer", "frontendReviewer"), ("backend_owner", "backendOwner"), ("backend_reviewer", "backendReviewer")]:
            require(row[column] == feature[field], f"Matrix mismatch for {feature_id}: {column}")
        require(set(feature["apiOperations"]) <= set(api_ids), "Feature references unknown API operation")
        require(set(feature["backendFiles"] + feature["frontendFiles"]) <= paths, "Feature references unknown planned path")
    for name in ["BACKEND_SPECIFICATION_EN.md", "FRONTEND_SPECIFICATION_EN.md"]:
        content = (ROOT / name).read_text(encoding="utf-8")
        for feature_id in ids:
            require(content.count("## " + feature_id + " ") == 1, f"Missing or duplicated {feature_id} in {name}")
    schema = (ROOT / "database/001_schema.sql").read_text(encoding="utf-8")
    actual_tables = set(re.findall(r"CREATE TABLE ([a-z_]+) \(", schema))
    expected_tables = {table["name"] for table in model["tables"]}
    require(actual_tables == expected_tables and len(actual_tables) == 77, "Schema tables differ from model")
    erd = (ROOT / "diagrams/source/01-erd.mmd").read_text(encoding="utf-8")
    for table in model["tables"]:
        require("    " + table["name"] + " {" in erd, "Missing ERD table " + table["name"])
        for column in table["columns"]:
            if column["ref"]:
                require(column["ref"] in expected_tables, "Unknown FK target")
                require(f"REFERENCES {column['ref']}(id)" in schema, "Missing SQL FK")
    for name in ["01-erd", "02-class", "03-use-cases", "04-activity", "05-sequence"]:
        svg_path = ROOT / "diagrams/rendered" / (name + ".svg")
        svg = svg_path.read_text(encoding="utf-8")
        ET.parse(svg_path)
        require("<foreignObject" not in svg and "<text" in svg, "Nonportable or missing diagram labels")
        require((ROOT / "diagrams/rendered" / (name + ".png")).stat().st_size > 1000, "Missing PNG diagram")
    for source in read_json("references/source-manifest.json")["sources"]:
        require(hashlib.sha256((ROOT / source["file"]).read_bytes()).hexdigest() == source["sha256"], "Changed original reference " + source["file"])
    class Links(HTMLParser):
        def handle_starttag(self, tag, attributes):
            attrs = dict(attributes)
            value = attrs.get("href") if tag == "a" else attrs.get("src") if tag in {"img", "script"} else None
            if value and not value.startswith(("#", "https:", "http:", "data:")):
                require((ROOT / value).exists(), "Missing viewer file " + value)
    Links().feed((ROOT / "START_HERE.html").read_text(encoding="utf-8"))
    print(json.dumps({"status": "PASS", "features": len(features), "tables": len(actual_tables), "api_operations": len(api_ids), "sprints_without_dates": len(sprint_ids), "checks": "registry, owners, reviewers, matrices, file paths, schema names, ERD, SVG labels, source hashes and viewer links", "not_checked": "application implementation, SQL execution, actual network, performance or backup restore"}, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    try:
        main()
    except Exception as error:
        print("FAIL: " + str(error), file=sys.stderr)
        raise SystemExit(1)
