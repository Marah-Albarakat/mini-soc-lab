from collections import Counter
from pathlib import Path

log_file = Path(__file__).resolve().parent.parent / "logs" / "sample_auth.log"
failed_ips = Counter()

for line in log_file.read_text(encoding="utf-8").splitlines():
    if line.startswith("FAILED_LOGIN"):
        parts = dict(item.split("=", 1) for item in line.split()[1:])
        failed_ips[parts["ip"]] += 1

print("=== Mini SOC Alert Report ===")
for ip, count in failed_ips.items():
    status = "ALERT (Brute-Force?)" if count >= 3 else "Watch"
    print(f"{ip} -> {count} failed attempts [{status}]")
