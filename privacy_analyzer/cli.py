import typer
from typing import Optional

from .scanner import scan_directory
from .detector.matcher import match_patterns
from .report import generate_markdown_report, export_json


app = typer.Typer(help="Privacy Analyzer — Detecta secretos y credenciales en el código.")


# =============================================================
# Comando principal: SCAN
# =============================================================

@app.command()
def scan(
    path: str = typer.Argument(".", help="Directorio a escanear"),
    output: str = typer.Option("sast_report.md", "--output", "-o", help="Archivo de salida del reporte"),
    json_output: Optional[str] = typer.Option(None, "--json", help="Exportar reporte en formato JSON"),
):
    """
    Escanea un directorio en busca de credenciales, secretos y patrones sensibles.
    Genera un reporte tipo SAST.
    """

    typer.echo(f"📁 Escaneando: {path} ...")

    # 1. Escanear archivos
    files = scan_directory(path)

    # 2. Ejecutar matchers en cada archivo
    typer.echo("🔍 Analizando archivos...")

    total_issues = 0
    for file in files:
        file["issues"] = match_patterns(file["file_path"])
        total_issues += len(file["issues"])

    typer.echo(f"✔️ Análisis completado. Issues encontrados: {total_issues}")

    # 3. Generar reporte principal
    typer.echo(f"📝 Generando reporte: {output}")
    generate_markdown_report(files, output)

    # 4. Exportar JSON si corresponde
    if json_output:
        typer.echo(f"📦 Exportando JSON: {json_output}")
        export_json(files, json_output)

    typer.echo("✅ Finalizado.")


# =============================================================
# ENTRYPOINT
# =============================================================

def main():
    app()


if __name__ == "__main__":
    main()
