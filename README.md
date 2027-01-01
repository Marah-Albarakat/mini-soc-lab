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
```

## Sample Output
- **Port Check (`127.0.0.1`):** `22`, `80`, `443`, `3389`, `8000` are `CLOSED`; `445` is `OPEN [Review exposure]`.
- **Log Analysis:** `192.168.1.50` flagged as `ALERT: Brute-Force?` (3 failed attempts); `203.0.113.9` flagged as `Watch` (1 failed attempt).

## Scenario Walkthrough
- **Detected:** Repeated failed logins from `192.168.1.50` alongside local TCP port `445` (SMB) listening.
- **Classification:** `192.168.1.50` -> High/Alert (potential brute-force); `203.0.113.9` -> Low/Watch; Port `445` -> Exposure review.
- **Recommendation:** Rate-limit/block repeated failed IPs, enforce MFA/lockout policies, and review/restrict SMB (`445`) via firewall rules.

## Disclaimer
Educational and authorized lab use only. All scans and analyses were performed solely on owned/authorized local systems.

## Contact
- GitHub: [Marah-Albarakat](https://github.com/Marah-Albarakat)
- Email: `M.albarakat.cybersec.kw@outlook.com`


