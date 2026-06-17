from collections import defaultdict


FAILED_LOGIN_THRESHOLD = 5


def detect_brute_force(logs):
    """
    Detect brute force attacks:
    5 or more failed logins from same IP.
    """

    failed_logins = defaultdict(int)

    alerts = []

    for log in logs:

        if log["event"] == "LOGIN_FAILED":
            failed_logins[log["ip"]] += 1

    for ip, count in failed_logins.items():

        if count >= FAILED_LOGIN_THRESHOLD:

            alerts.append({
                "alert_type": "BRUTE_FORCE",
                "source_ip": ip,
                "severity": "HIGH",
                "count": count
            })

    return alerts