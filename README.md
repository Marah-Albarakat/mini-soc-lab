# Mini SOC and Vulnerability Lab

Hands-on cybersecurity lab built with Python for log monitoring (SOC) and local port exposure checks.

## Tools & Requirements
- **Python 3.x** (standard library only — no external packages required)
- **Git & GitHub** for version control
- **VS Code & PowerShell**

## Structure
- `soc/` – SOC monitoring and log analysis (`log_analyzer.py`)
- `vuln-scanner/` – Local port exposure checker (`port_checker.py`)
- `logs/` – Sample authentication log files (`sample_auth.log`)
- `reports/` – Consolidated lab summary report (`summary_report.md`)

## How to Run
Run from the project root folder:

```powershell
python soc/log_analyzer.py
python vuln-scanner/port_checker.py

