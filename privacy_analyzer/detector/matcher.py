import re
import yaml

from ..entropy import shannon_entropy


def load_patterns():
    """
    Carga patterns.yaml y devuelve siempre una lista de reglas.
    """
    import os
    base = os.path.dirname(__file__)
    path = os.path.join(base, "patterns.yaml")

    with open(path, "r", encoding="utf-8") as f:
        data = yaml.safe_load(f) or {}

    # Si el YAML contiene "rules: [...]"
    if isinstance(data, dict) and "rules" in data:
        return data["rules"]

    # Si el YAML ya es una lista
    if isinstance(data, list):
        return data

    return []


def analyze_line(line: str, line_number: int, patterns: list):
    """
    Aplica regex + entropía en una sola línea.
    """
    issues = []

    for rule in patterns:
        rule_name = rule.get("name", rule.get("rule_id", "Unknown"))
        regex = rule.get("regex")
        severity = rule.get("severity", "medium")

        if not regex:
            continue

        matches = re.finditer(regex, line)
        for m in matches:
            issues.append({
                "type": rule_name,
                "match": m.group(0),
                "line": line_number,
                "severity": severity
            })

    # Detección de alta entropía
    words = re.findall(r"[A-Za-z0-9_\-]{16,}", line)
    for token in words:
        if shannon_entropy(token) >= 4.0:
            issues.append({
                "type": "High Entropy String",
                "match": token,
                "line": line_number,
                "severity": "high"
            })

    return issues


def match_patterns(file_path: str):
    """
    Aplica las reglas a cada línea del archivo.
    """
    issues = []
    patterns = load_patterns()

    try:
        with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
            for i, line in enumerate(f, start=1):
                issues.extend(analyze_line(line, i, patterns))

    except Exception as e:
        issues.append({
            "type": "FileError",
            "match": str(e),
            "line": None,
            "severity": "low"
        })

    return issues
