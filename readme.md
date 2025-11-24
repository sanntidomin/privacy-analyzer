# Privacy Analyzer

Privacy Analyzer is a 100% local static analysis tool designed to detect sensitive data accidentally exposed in source code. It scans directories, analyzes files, and identifies potential leaks such as credentials, tokens, emails, DNI/CUIT numbers, high‑entropy secrets, IPs, and more.

The tool performs offline analysis and produces a detailed SAST-style report.

## Features

- Full local offline scanning (no APIs, no external calls)
- Detects:
  - Emails
  - DNI / CUIT (Argentina)
  - JWT tokens
  - API keys (OpenAI, GitHub, etc.)
  - Hardcoded passwords
  - Private IP addresses
  - High entropy strings (probable secrets)
- Supports common file types:
  `.py`, `.js`, `.ts`, `.json`, `.env`, `.yaml`, `.yml`
- Clean HTML/Markdown/JSON output
- CLI-friendly
- Easily extendable with custom regex rules

## Installation

Clone the repository:

```
git clone https://github.com/sanntidomin/privacy-analyzer.git
cd privacy-analyzer
```

Create a virtual environment (recommended):

```
python -m venv venv
source venv/bin/activate        # Linux / macOS
venv\Scripts\activate         # Windows
```

Install the package locally:

```
pip install .
```

## Usage

Run the analyzer on any directory:

```
privacy-analyzer .
```

Generate a custom output file:

```
privacy-analyzer . -o report.md
```

Export report as JSON:

```
privacy-analyzer . --json report.json
```

## Project Structure

```
privacy_analyzer/
│
├── cli.py               # Command-line interface
├── scanner.py           # Directory walker & file selector
├── report.py            # Markdown/HTML/JSON report generator
├── entropy.py           # Shannon entropy calculator
│
├── detector/
│   ├── matcher.py       # Regex + entropy matching
│   ├── heuristics.py    # Future heuristic detectors
│   └── patterns.yaml    # Editable detection rules
│
templates/
│   └── report.html      # HTML report template
```

## Extending the Tool

You can add new detection rules by editing:

```
privacy_analyzer/detector/patterns.yaml
```

Example rule:

```yaml
password:
  name: "Hardcoded Password"
  regex: "(password\s*=\s*['\"]\w+['\"])"
  severity: "high"
  suggestion: "Use environment variables instead of hardcoding passwords."
```

## Testing

Run test suite:

```
pytest
```

## License

This project is licensed under the MIT License.

© 2025 Santiago Domínguez
