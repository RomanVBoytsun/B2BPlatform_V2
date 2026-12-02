"""FIN-03: structural checks, not full semantic equivalence."""
import json
import re

def audit_md_json(root):
    domain = root / "02-architecture/02-domain-model/joining-contract-traceability"
    paths = sorted(domain.glob("*.json")) + [root / "06-development/02-proof-of-concept/poc-audit.json"]
    errors, results = [], []
    def walk(x):
        if isinstance(x, dict):
            yield x
            for v in x.values():
                yield from walk(v)
        elif isinstance(x, list):
            for v in x:
                yield from walk(v)
    def unique(ids):
        return len(ids) == len(set(ids))
    def token_present(value, text):
        return bool(re.search(r"(?<![\w-])" + re.escape(value) + r"(?![\w-])", text))
    for path in paths:
        md = path.with_suffix(".md")
        if not md.exists():
            continue
        data = json.loads(path.read_text(encoding="utf-8"))
        text = md.read_text(encoding="utf-8")
        name = path.stem
        issues = []
        rows = list(walk(data))
        criteria = [r for r in rows if isinstance(r.get("criterion"), str)]
        if "Режим MD/JSON:" not in text:
            issues.append("Missing representation mode")
        if name.startswith("td-"):
            topics = data["topics"]
            if len(topics) != 9 or not unique([r["id"] for r in topics]):
                issues.append("Invalid topic count or duplicate topic")
            header = text.split("\n\n")[2]
            if data["detail_status"] not in header or data["status"] not in header:
                issues.append("Header status mismatch")
            # Require a criterion or topic title in the row of its own ID.
            table_rows = [list(map(str.strip, line.split("|")[1:-1]))
                          for line in text.splitlines() if line.startswith("|")]
            def row_matches(identifier, value):
                return any(cells and cells[0] == identifier and value in cells[1:]
                           for cells in table_rows)
            for topic in topics:
                if not row_matches(topic["id"], topic["title"]):
                    issues.append("Topic row mismatch: " + topic["id"])
            for row in criteria:
                if isinstance(row.get("id"), str):
                    if not row_matches(row["id"], row["criterion"]):
                        issues.append("Criterion row mismatch: " + row["id"])
                elif row["criterion"] not in text:
                    issues.append("Criterion text absent: " + str(row.get("id")))
            # IDs are unique within definition collections; references may repeat.
            for row in rows:
                if isinstance(row.get("id"), str) and not token_present(row["id"], text):
                    issues.append("ID absent: " + row["id"])
        if name in ("traceability", "residual-guarantees"):
            ids = [r["rule_id"] for r in data["records"]]
            if set(ids) != {"JC-" + str(i).zfill(2) for i in range(1, 511)} or len(ids) != 510:
                issues.append("Invalid JC set")
            if name == "traceability" and not set(ids) <= set(re.findall(r"\bJC-\d+\b", text)):
                issues.append("JC absent from Markdown")
        if name == "residual-guarantees":
            review = data["sufficiency_review"]
            for entries, count in [(review["proposed_checks"], 74), (review["control_crosswalk"]["records"], 100)]:
                ids = [r["id"] for r in entries]
                if len(ids) != count or not unique(ids) or any(not token_present(i, text) for i in ids):
                    issues.append("Invalid residual index")
        if name == "poc-audit":
            ids = [s["id"] for r in data["records"] for s in r["scenarios"]]
            if len(data["records"]) != 8 or len(ids) != 95 or not unique(ids):
                issues.append("Invalid PoC count or duplicate scenario")
            if any(not token_present(i, text) for i in ids):
                issues.append("Scenario absent from index")
        if name in ("ddd-audit", "security-audit", "transaction-audit", "technical-decisions"):
            ids = [r["id"] for r in data["records"]]
            if not unique(ids) or any(not token_present(i, text) for i in ids):
                issues.append("Invalid primary record index")
        errors.extend(name + ": " + i for i in issues)
        results.append({"pair":name,"criterion_fields":len(criteria),"errors":issues})
    if len(results) != 20:
        errors.append("Expected 20 CT-001 pairs; update scope explicitly")
    return {"pairs":len(results),"errors":errors,"results":results,"scope":"Structural subset; not semantic equivalence or technical verification"}
