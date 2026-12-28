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
  
