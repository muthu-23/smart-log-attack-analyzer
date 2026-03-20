# Smart Log Attack Analyzer

## Overview

Smart Log Attack Analyzer is a cybersecurity tool designed to detect and analyze authentication-based attacks such as brute force attempts and account compromises from system logs.

This project simulates real-world attack scenarios using SSH logs and identifies suspicious behavior based on login patterns, frequency, and success/failure sequences.

---

## Features

* Detects brute force attacks based on failed login attempts
* Identifies account compromise (failed attempts followed by success)
* Supports real-world SSH logs (Kali Linux - journalctl)
* Tracks activity per IP and per user
* Performs time-based attack detection
* Generates threat scores based on behavior
* Provides Geo-IP location lookup
* Exports results to JSON report

---

## Technologies Used

* Python
* Regular Expressions
* System Log Analysis
* CLI (Command Line Interface)
* JSON Reporting
* External API (IP Geolocation)

---

## Project Structure

```
log_analyzer/
│
├── analyzer.py
├── real.log
├── report.json
└── README.md
```

---

## How It Works

1. Reads system log file
2. Extracts IP address, timestamp, and user
3. Identifies failed and successful login attempts
4. Analyzes rapid login attempts within a time window
5. Classifies activity into:

   * Normal
   * Suspicious
   * Brute Force Attack
   * Compromised
6. Generates a structured report

---

## Usage

```
python analyzer.py real.log
```

---

## Sample Output

```
[HIGH] IP Address : 127.0.0.1
Location         : Unknown
Target User      : root
Failed Attempts  : 19
Rapid Attempts   : 19 in 60s window
Threat Score     : 100/100
Status           : BRUTE FORCE ATTEMPT (Unsuccessful)
```

---

## Real-World Simulation

Attack simulation was performed using Hydra on a local SSH server. Logs were collected using:

```
journalctl -u ssh
```

---

## Future Improvements

* Real-time log monitoring
* Web dashboard for visualization
* Support for multiple log formats
* Machine learning-based anomaly detection

---

## Author

Muthusamy T
Cybersecurity Student | Python | Security Tools
