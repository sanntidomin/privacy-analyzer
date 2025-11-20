import json
import datetime
from collections import Counter

# Colores estilo CI/SAST (Markdown HTML)
SEVERITY_COLORS = {
    "critical": "#FF0000",
    "high": "#FF5733",
    "medium": "#FFC300",
    "low": "#3498DB",
    "info": "#AAAAAA"
}

def severity_sort(sev):
    order = ["critical", "high", "medium", "low", "info"]
    return order.index(sev) if sev in order else 999


# ============================================================
# GENERADOR DEL INFORME MARKDOWN (SAST)
# ============================================================

def generate_markdown_report(results, output_path="sast_report.md"):
    """
    results = [
        {
            "file_path": "...",
            "issues": [
                {
                    "rule_id": "...",
                    "description": "...",
                    "severity": "...",
                    "match": "...",
                    "start": N,
                    "end": M
                }
            ]
        }
    ]
    """

    # recolectar issues
    all_issues = []
    for file in results:
        for issue in file["issues"]:
            all_issues.append(issue)

    # conteo por severidad
    severities = Counter([i["severity"] for i in all_issues])

    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    md = []

    # HEADER
    md.append("# 🛡️ SAST Security Report")
    md.append(f"**Generated:** {timestamp}")
    md.append(f"**Total files scanned:** {len(results)}")
    md.append(f"**Total issues found:** {len(all_issues)}")
    md.append("---\n")

    # SUMMARY SECTION
    md.append("## 📊 Summary by Severity")

    if not all_issues:
        md.append("✔️ No issues found.")
    else:
        for sev, count in sorted(severities.items(), key=lambda x: severity_sort(x[0])):
            color = SEVERITY_COLORS.get(sev, "#ccc")
            md.append(f"- <span style='color:{color};font-weight:bold'>{sev.upper()}</span>: **{count}**")

    md.append("\n---\n")

    # ISSUES TABLE
    md.append("## 🔍 Issues Summary Table")
    if all_issues:
        md.append("| Severity | Rule | Description | Match | File | Position |")
        md.append("|----------|------|-------------|--------|-------|-----------|")

        for issue in sorted(all_issues, key=lambda i: severity_sort(i["severity"])):
            sev = issue["severity"]
            color = SEVERITY_COLORS.get(sev, "#ccc")

            md.append(
                f"| <span style='color:{color};font-weight:bold'>{sev.upper()}</span> "
                f"| {issue['rule_id']} "
                f"| {issue['description']} "
                f"| `{issue['match']}` "
                f"| `{issue['file_path']}` "
                f"| {issue['start']}–{issue['end']} |"
            )
    else:
        md.append("✔️ No issues to show.")

    md.append("\n---\n")

    # SECTION PER FILE
    md.append("## 📁 File Details")
    for file in results:
        path = file["file_path"]
        md.append(f"### `{path}`")

        if not file["issues"]:
            md.append("✔️ No issues.\n")
            continue

        for issue in file["issues"]:
            color = SEVERITY_COLORS.get(issue["severity"], "#ccc")

            md.append(
                f"- **Rule:** {issue['rule_id']}  \n"
                f"  **Severity:** <span style='color:{color};font-weight:bold'>{issue['severity']}</span>  \n"
                f"  **Description:** {issue['description']}  \n"
                f"  **Match:** `{issue['match']}`  \n"
                f"  **Position:** {issue['start']}–{issue['end']}  "
            )

        md.append("\n---")

    # WRITE FILE
    with open(output_path, "w", encoding="utf-8") as f:
        f.write("\n".join(md))

    return output_path


# ============================================================
# EXPORT JSON (para CI/CD, pipelines SAST)
# ============================================================

def export_json(results, output_path="sast_report.json"):
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=4, ensure_ascii=False)
    return output_path


if __name__ == "__main__":
    # Test rápido
    fake_results = [
        {
            "file_path": "example.py",
            "issues": [
                {
                    "rule_id": "AWS_KEY",
                    "description": "Posible AWS Access Key",
                    "severity": "high",
                    "match": "AKIA1234567890ABCDE",
                    "start": 10,
                    "end": 30,
                    "file_path": "example.py"
                }
            ]
        }
    ]

    print(generate_markdown_report(fake_results))
    print(export_json(fake_results))
