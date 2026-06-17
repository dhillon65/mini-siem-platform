import json
import os


ALERT_FILE = "alerts/alerts.json"


def save_alerts(alerts):
    """
    Save alerts to alerts.json
    """

    os.makedirs("alerts", exist_ok=True)

    with open(ALERT_FILE, "w") as file:
        json.dump(alerts, file, indent=4)


def load_alerts():
    """
    Load alerts from alerts.json
    """

    if not os.path.exists(ALERT_FILE):
        return []

    with open(ALERT_FILE, "r") as file:
        return json.load(file)