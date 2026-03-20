import re
import sys
import json
from datetime import datetime
import urllib.request

if len(sys.argv) < 2:
    print("Usage: python analyzer.py <logfile>")
    exit()

log_file = sys.argv[1]

ip_data = {}

def get_location(ip):
    try:
        with urllib.request.urlopen(f"http://ip-api.com/json/{ip}") as response:
            data = json.loads(response.read())
            if data["status"] == "success":
                return f'{data["country"]}, {data["city"]}'
    except:
        return "Unknown"
    return "Unknown"

with open(log_file, "r") as file:
    for line in file:
        line = line.strip()

        ip_match = re.search(r'(\d+\.\d+\.\d+\.\d+)', line)
        time_match = re.search(r'(\d{2}:\d{2}:\d{2})', line)

        user_match = re.search(r'for (\w+)', line) or re.search(r'user \((\w+)\)', line)

        if not ip_match or not time_match or not user_match:
            continue

        ip = ip_match.group(1)
        time_obj = datetime.strptime(time_match.group(1), "%H:%M:%S")
        user = user_match.group(1)

        if ip not in ip_data:
            ip_data[ip] = {}

        if user not in ip_data[ip]:
            ip_data[ip][user] = {
                "times": [],
                "failed": 0,
                "success": False
            }

        if "Failed password" in line or "password check failed" in line:
            ip_data[ip][user]["failed"] += 1
            ip_data[ip][user]["times"].append(time_obj)

        elif "Accepted password" in line:
            ip_data[ip][user]["success"] = True
            ip_data[ip][user]["times"].append(time_obj)

report = []
compromised_count = 0

print("\n========== LOG ANALYSIS REPORT ==========\n")

for ip, users in ip_data.items():
    location = get_location(ip)

    for user, data in users.items():
        times = sorted(data["times"])
        failed = data["failed"]
        success = data["success"]

        rapid_attempts = 0

        for i in range(len(times)):
            count = 1
            for j in range(i + 1, len(times)):
                diff = (times[j] - times[i]).seconds
                if diff <= 60:
                    count += 1
                else:
                    break
            rapid_attempts = max(rapid_attempts, count)

        if success and failed > 0:
            status = "COMPROMISED"
            severity = "CRITICAL"
            compromised_count += 1

        elif failed >= 10 or rapid_attempts > 5:
            status = "BRUTE FORCE ATTEMPT (Unsuccessful)"
            severity = "HIGH"

        elif failed > 0:
            status = "SUSPICIOUS ACTIVITY"
            severity = "MEDIUM"

        else:
            status = "NORMAL"
            severity = "LOW"

        threat_score = min(100, failed * 5 + rapid_attempts * 5)

        print(f"[{severity}] IP Address : {ip}")
        print(f"Location       : {location}")
        print(f"Target User    : {user}")
        print(f"Failed Attempts: {failed}")
        print(f"Rapid Attempts : {rapid_attempts} in 60s")
        print(f"Threat Score   : {threat_score}/100")
        print(f"Status         : {status}")
        print("----------------------------------------")

        report.append({
            "ip": ip,
            "location": location,
            "user": user,
            "failed_attempts": failed,
            "rapid_attempts": rapid_attempts,
            "threat_score": threat_score,
            "status": status
        })

with open("report.json", "w") as f:
    json.dump(report, f, indent=4)

print("\n========== SUMMARY ==========\n")
print(f"Total IPs Analyzed : {len(ip_data)}")
print(f"Compromised IPs    : {compromised_count}")
print("JSON Report Saved  : report.json")
print("========================================\n")