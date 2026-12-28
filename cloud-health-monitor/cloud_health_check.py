services = [
    {"name": "mpesa-auth", "status": 200},
    {"name": "sms-gw", "status": 503},
    {"name": "wallet-api", "status": 200},
    {"name": "loans-api"},
]

for item in services:
    if "status" not in item:
        print("Error:", item["name"], "is missing status!")
    elif item["status"] != 200:
       print("Alert:", item["name"], "is down!")

error_counts = {}

with open("server.log", "r") as file:
    for line in file:
        parts = line.split()
        if parts[2] == "ERROR":
            endpoint = parts[3]
            error_counts[endpoint] = error_counts.get(endpoint, 0) + 1

print("Log Errors:", error_counts)
  
