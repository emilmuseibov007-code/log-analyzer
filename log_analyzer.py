import re
from collections import Counter

log_file = "sample.log"
report_file = "report.txt"

error_count = 0
warning_count = 0
failed_login_count = 0
ip_addresses = []

with open(log_file, "r", encoding="utf-8") as file:
    lines = file.readlines()

for line in lines:
    if "ERROR" in line:
        error_count += 1
    if "WARNING" in line:
        warning_count += 1
    if "FAILED LOGIN" in line:
        failed_login_count += 1

    found_ips = re.findall(r"\b\d{1,3}(?:\.\d{1,3}){3}\b", line)
    ip_addresses.extend(found_ips)

ip_counter = Counter(ip_addresses)
top_ips = ip_counter.most_common(5)

report = []
report.append("Log Analysis Report")
report.append("=" * 30)
report.append(f"Total lines analyzed: {len(lines)}")
report.append(f"ERROR entries: {error_count}")
report.append(f"WARNING entries: {warning_count}")
report.append(f"FAILED LOGIN entries: {failed_login_count}")
report.append("")
report.append("Top IP addresses:")
for ip, count in top_ips:
    report.append(f"{ip} - {count} times")

with open(report_file, "w", encoding="utf-8") as file:
    file.write("\n".join(report))

print("\n".join(report))
print(f"\nReport saved to {report_file}")