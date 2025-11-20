import os


IGNORED_DIRS = {
    ".git",
    "__pycache__",
    "env",
    "venv",
    ".venv",
    "node_modules",
    "dist",
    "build"
}

ALLOWED_EXTENSIONS = {
    ".py", ".js", ".ts",
    ".env", ".json", ".yml", ".yaml"
}


def should_ignore_dir(dirname: str) -> bool:
    return dirname in IGNORED_DIRS


def should_scan_file(filename: str) -> bool:
    _, ext = os.path.splitext(filename)
    return ext in ALLOWED_EXTENSIONS


def scan_file(path: str):
    """
    Lee un archivo línea por línea y retorna issues detectados.
    """
    issues = []

    try:
        with open(path, "r", encoding="utf-8", errors="ignore") as f:
            for line_number, line in enumerate(f, start=1):
                line_issues = run_matchers(line, path, line_number)
                if line_issues:
                    issues.extend(line_issues)
    except Exception as e:
        print(f"[ERROR] No se pudo leer: {path} – {e}")

    return issues


def scan_directory(root_path: str):
    """
    Recorre el directorio raíz, escanea archivos y devuelve:

    [
        {
            "file_path": "...",
            "issues": [
                {
                    "type": "...",
                    "value": "...",
                    "line": int,
                    "severity": "...",
                    "suggestion": "..."
                }
            ]
        }
    ]
    """
    results = []

    for dirpath, dirnames, filenames in os.walk(root_path):
        # Filtrar directorios ignorados
        dirnames[:] = [d for d in dirnames if not should_ignore_dir(d)]

        # Procesar archivos
        for filename in filenames:
            if should_scan_file(filename):
                full_path = os.path.join(dirpath, filename)

                file_issues = scan_file(full_path)

                results.append({
                    "file_path": full_path,
                    "issues": file_issues
                })

    return results


# TEST MANUAL
if __name__ == "__main__":
    import json
    data = scan_directory(".")
    print(json.dumps(data, indent=4))
