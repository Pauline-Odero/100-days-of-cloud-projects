# Cloud Health Monitor CLI

A Python script that checks microservice health, validates API payloads, and parses server logs.

### Progress Checklist
- [x] **Brick 1 :**Service status checker (flags non-200 responses)
- [x] **Brick 2 :**Safe payload key validation
- [x] **Brick 3 :**Server error log parser
- [x] **Brick 4 :**Disk and network health check

## How to Run
```bash
python3 cloud_health_check.py
```

## Sample Output
```text
Alert: sms-gw is down! 
Error: loans-api is missing status! 
Log Errors: {'/api/v1/payments':3, '/api/v1/auth':1} 
Disk Used: 14.2 % 
Network Status:200
```
