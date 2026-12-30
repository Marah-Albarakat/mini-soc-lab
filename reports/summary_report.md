# Mini SOC & Vulnerability Lab — Summary Report

- **SOC Log Analysis:** Detected `192.168.1.50` with 3 failed logins (`ALERT: Brute-Force?`) and `203.0.113.9` with 1 failed login (`Watch`).
- **Port Exposure Check (127.0.0.1):** Port `445` is `OPEN` (`Review exposure`); ports `22`, `80`, `443`, `3389`, and `8000` are `CLOSED`.
- **Next Step:** Restrict/review SMB exposure on port 445 and correlate auth logs with host posture checks.
