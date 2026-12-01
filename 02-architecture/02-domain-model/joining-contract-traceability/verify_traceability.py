"""Validate CT-001 traceability structure and regenerate its Markdown view."""
import json
import re
import sys
from pathlib import Path

root = Path(__file__).resolve().parent
data = json.loads((root / "traceability.json").read_text(encoding="utf-8"))
canonical = root / data["canonical_rule_file"]
ids = re.findall(r"^\|\s*(JC-\d+)\s*\|", canonical.read_text(encoding="utf-8"), re.M)
records = data["records"]
groups = data["group_hints"]
rids = [r["rule_id"] for r in records]
expected = [f"JC-{i:02d}" for i in range(1, data["baseline_rule_count"] + 1)]
errors = []
if len(ids) != len(set(ids)) or set(ids) != set(expected):
    errors.append("Canonical rule identifiers are incomplete or duplicated")
if len(rids) != len(set(rids)) or set(rids) != set(expected):
    errors.append("Trace records are incomplete or duplicated")
if len({r["trace_id"] for r in records}) != len(records):
    errors.append("Duplicate trace identifiers")
for r in records:
    n = int(r["rule_id"].split("-")[1])
    matches = [g for g in groups if g["start"] <= n <= g["end"]]
    if len(matches) != 1 or matches[0]["id"] != r["group_id"]:
        errors.append(f"Invalid group: {r['rule_id']}")
    if r["verification_status"].startswith("Passed") and not (r["evidence_references"] and r["verified_version"] and r["verified_at"] and r["responsible"]):
        errors.append(f"Missing evidence: {r['rule_id']}")
    if r["coverage_status"].startswith("Mapped") and not (r["requirement_references"] and r["scenario_references"] and r["acceptance_criteria"]):
        errors.append(f"Incomplete mapping: {r['rule_id']}")
    for k in ("requirement_references", "decision_references", "artifact_references", "scenario_references", "evidence_references"):
        for ref in r[k]:
            if isinstance(ref, str) and ref.startswith(("./", "../")) and not (root / ref.split("#", 1)[0]).exists():
                errors.append(f"Invalid local reference: {ref}")
md = "# Трассируемость CT-001\n\nСформировано из [traceability.json](traceability.json). Групповые связи предварительные; индивидуальные записи не сопоставлены.\n\n| Группа | Правила | Область | Источник-кандидат | UC / сценарии | PoC-кандидат | ADR-кандидат |\n|---|---|---|---|---|---|---|\n"
md += "\n".join(f"| {g['id']} | JC-{g['start']:02d}–{g['end']} | {g['title']} | {g['source_hint']} | {g['scenario_hint']} | {g['poc_hint']} | {g['adr_hint']} |" for g in groups)
md += "\n\n## Индивидуальные записи\n\n| Правило | Группа | Архитектура | Покрытие | Проверка |\n|---|---|---|---|---|\n"
md += "\n".join(f"| {r['rule_id']} | {r['group_id']} | {r['architecture_status']} | {r['coverage_status']} | {r['verification_status']} |" for r in records) + "\n"
target = root / "traceability.md"
if "--generate" in sys.argv:
    target.write_text(md, encoding="utf-8")
elif target.read_text(encoding="utf-8") != md:
    errors.append("Markdown and JSON disagree")
print(f"Rules: {len(ids)}; records: {len(records)}")
print(f"Unmapped: {sum(r['coverage_status'].startswith('Unmapped') for r in records)}")
print(f"Not Run: {sum(r['verification_status'].startswith('Not Run') for r in records)}")
for error in errors:
    print(error)
sys.exit(bool(errors))
