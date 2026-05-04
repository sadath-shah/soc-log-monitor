from datetime import datetime

def detect_bruteforce(db, log):
    if log.get("event") != "failed_login":
        return

    ip = log.get("ip")

    count = db.logs.count_documents({
        "ip": ip,
        "event": "failed_login"
    })

    # 🎯 Severity logic
    if count >= 5:
        severity = "high"
    elif count >= 3:
        severity = "medium"
    else:
        severity = "low"

    # Only alert if meaningful
    if count >= 2:
        alert = {
            "type": "brute_force",
            "ip": ip,
            "count": count,
            "timestamp": str(datetime.now()),
            "severity": severity
        }

        db.alerts.insert_one(alert)