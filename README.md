
# SOC Threat Detection & Incident Response Platform

## About the Project

I built this project to understand how a SOC analyst monitors security events and investigates suspicious activities.

I used Kali Linux to generate SSH login activity, Splunk to collect and search the logs, and Python to analyze the collected evidence.

The main focus of this project was detecting repeated failed SSH login attempts and understanding how to investigate and respond to them.

## Tools and Technologies

- Kali Linux
- Splunk Enterprise
- Systemd Journald
- SSH
- SPL
- Python

## What I Worked On

**1. Linux Log Collection**

Used systemd journald to collect SSH authentication events from my Kali Linux machine and configured Splunk to receive those logs.

**2. SSH Brute-Force Detection**

Generated multiple failed SSH login attempts in my local lab. I searched for these events in Splunk and created an SPL query to identify repeated failures.

**3. Log Investigation**

Examined usernames, source IP addresses, timestamps, and the number of failed attempts to understand the activity recorded in the logs.

**4. Incident Response**

Practised stopping the SSH service as a containment step, saving the relevant logs as evidence, and restarting the service during recovery.

**5. Python Log Analysis**

Wrote a Python script to read the saved SSH logs, identify failed login attempts, group them by username and IP address, and generate a simple security report.

## Project Folder Structure

```text
SOC_project/
├── documentation/
├── evidence/
│   └── ssh_incident_evidence.log
├── reports/
│   └── soc_security_report.txt
├── screenshots/
├── scripts/
│   └── ssh_log_analyzer.py
└── README.md
```

## What I Learned

- How Linux records SSH authentication activity.
- How to send system logs to Splunk.
- How to search and investigate events using SPL.
- How repeated login failures can indicate brute-force activity.
- How to preserve logs during an investigation.
- How Python can help automate basic log analysis.

## Note

This project was developed and tested in my own virtual lab. The SSH login attempts were generated locally for learning purposes. The Python script analyzes saved logs; it is not a live monitoring system.
