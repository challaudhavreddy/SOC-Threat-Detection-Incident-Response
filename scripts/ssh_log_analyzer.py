import re
from collections import Counter

log_file = "/home/kali/ssh_incident_evidence.log"
report_file = "/home/kali/soc_security_report.txt"

attempts = Counter()

# Read SSH logs
with open(log_file, "r") as file:
    for line in file:
        if "Failed password" in line:
            match = re.search(
                r"Failed password for (?:invalid user )?(\S+) from (\S+)",
                line
            )

            if match:
                username = match.group(1)
                source_ip = match.group(2)
                attempts[(username, source_ip)] += 1

# Generate security report
report_lines = ["===== SOC SECURITY REPORT =====\n"]

for (username, source_ip), count in attempts.items():

    if count >= 10:
        severity = "HIGH"
    elif count >= 5:
        severity = "MEDIUM"
    else:
        severity = "LOW"

    report_lines.append(f"Username: {username}\n")
    report_lines.append(f"Source IP: {source_ip}\n")
    report_lines.append(f"Failed attempts: {count}\n")
    report_lines.append(f"Severity: {severity}\n")
    report_lines.append("------------------------------\n")

# Save report
with open(report_file, "w") as report:
    report.writelines(report_lines)

print("Report generated successfully!")
print(f"Total suspicious login patterns: {len(attempts)}")
print(f"Report location: {report_file}")
