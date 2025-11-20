import re
from privacy_analyzer.entropy import shannon_entropy


def detect_high_entropy_strings(line: str, min_entropy: float = 4.0, min_length: int = 20):
    """
    Detecta cadenas con entropía alta (posibles secretos).
    """
    issues = []
    
    # Detecta cualquier string largo alfanumérico
    candidates = re.findall(r"[A-Za-z0-9+/=]{20,}", line)

    for candidate in candidates:
        ent = shannon_entropy(candidate)

        if ent >= min_entropy and len(candidate) >= min_length:
            issues.append({
                "match": candidate,
                "pattern": "high_entropy_secret",
                "severity": "high"
            })

    return issues


def detect_hardcoded_passwords(line: str):
    """
    Detecta contraseñas hardcodeadas débiles.
    """
    issues = []

    # password = "1234", passwd="hola", etc.
    pattern = re.compile(r'(password|passwd|pwd|clave)\s*=\s*["\'](.{1,40})["\']', re.I)

    m = pattern.search(line)
    if m:
        key = m.group(1)
        value = m.group(2)

        # Podés hacerlo más estricto si querés
        if len(value) < 3:
            severity = "low"
        elif value.isnumeric():
            severity = "medium"
        else:
            severity = "high"

        issues.append({
            "match": f"{key}={value}",
            "pattern": "hardcoded_password",
            "severity": severity
        })

    return issues


def analyze_line_with_heuristics(line: str):
    """
    Ejecuta todas las heurísticas disponibles en una línea de código y devuelve issues.
    """
    issues = []

    issues.extend(detect_high_entropy_strings(line))
    issues.extend(detect_hardcoded_passwords(line))

    return issues
