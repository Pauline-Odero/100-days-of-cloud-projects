services = [
    {"name": "mpesa-auth", "status": 200},
    {"name": "sms-gw", "status": 503},
    {"name": "wallet-api", "status": 200},
]

for item in services:
    if item["status"] != 200:
       print("Alert:", item["name"], is down!")
  
