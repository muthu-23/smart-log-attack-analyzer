# 🔐 Smart Log Attack Analyzer

A lightweight and practical Python-based cybersecurity tool that detects brute force attacks and account compromise attempts by analyzing SSH authentication logs using behavior and time-based analysis.

---

## 📌 Features

* 🔐 Detects brute force attacks from repeated failed login attempts
* 🚨 Identifies account compromise (failed attempts followed by success)
* 👤 Tracks activity per IP address and user
* ⏱️ Detects rapid login attempts within a configurable time window
* 📊 Generates threat scores based on attack behavior
* 🌍 Enriches logs with Geo-IP location data
* 📁 Exports results into structured JSON reports
* 🖥️ Simple and efficient CLI-based tool

---

## 🛠️ Built With

* Python 3
* re (Regular Expressions for log parsing)
* datetime (Time-based analysis)
* json (Report generation)
* urllib (Geo-IP API integration)

---

## 📂 Project Structure

```
smart-log-attack-analyzer/
│
├── .gitignore
├── LICENSE
├── README.md
├── analyzer.py
└── sample.log
```

---

## ⚙️ How It Works

1. Reads SSH authentication logs from a file
2. Extracts IP address, timestamp, and user information
3. Tracks failed and successful login attempts
4. Detects rapid login attempts within a defined time window
5. Classifies activity into:

   * Normal
   * Suspicious
   * Brute Force Attack
   * Compromised
6. Outputs results in terminal and JSON format

---

## 🚀 Usage

```
python analyzer.py sample.log
```

---

## 📊 Sample Output

```
========== LOG ANALYSIS REPORT ==========

[HIGH] IP Address : 192.168.1.10
Location         : Unknown
Target User      : root
Failed Attempts  : 12
Rapid Attempts   : 10 in 60s 
Threat Score     : 90/100
Status           : BRUTE FORCE ATTEMPT (Unsuccessful)
----------------------------------------

[CRITICAL] IP Address : 192.168.1.15
Location             : Unknown
Target User          : admin
Failed Attempts      : 5
Rapid Attempts       : 5 in 60s 
Threat Score         : 75/100
Status               : COMPROMISED
----------------------------------------

========== SUMMARY ==========

Total IPs Analyzed : 2
Compromised IPs    : 1
JSON Report Saved  : report.json

========================================
```

---

## 📈 Future Improvements

* Real-time log monitoring
* Web-based dashboard visualization
* Machine learning-based anomaly detection
* Support for multiple log formats

---

## 🧑‍💻 Author

Muthusamy T

B.Sc Cybersecurity Student

Vels University, Chennai

GitHub: [muthu-23]

---

## 🤝 Contributions

Contributions, suggestions, or improvements are welcome. Please open an issue or submit a pull request.

---

## ⭐ Star This Repository
If you found this helpful or educational, consider giving it a ⭐ to support this project and share with others!
