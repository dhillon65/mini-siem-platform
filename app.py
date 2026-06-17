from flask import Flask, render_template, jsonify
from siem.log_collector import collect_logs
from siem.parser import parse_logs
from siem.correlation_engine import detect_brute_force
from siem.alert_manager import save_alerts
from siem.database import (
    init_db,
    insert_log,
    insert_alert,
    get_log_count,
    get_alert_count
)

app = Flask(__name__)

LOG_FILE = "logs/sample_logs.txt"

# Initialize database
init_db()

# Process logs on startup
raw_logs = collect_logs(LOG_FILE)
parsed_logs = parse_logs(raw_logs)

for log in parsed_logs:
    insert_log(log)

alerts = detect_brute_force(parsed_logs)

save_alerts(alerts)

for alert in alerts:
    insert_alert(alert)


@app.route("/")
def dashboard():
    return render_template(
        "index.html",
        total_logs=get_log_count(),
        total_alerts=get_alert_count()
    )


@app.route("/alerts")
def alerts_page():
    return render_template("alerts.html", alerts=alerts)


@app.route("/api/stats")
def stats():
    return jsonify({
        "logs": get_log_count(),
        "alerts": get_alert_count()
    })


if __name__ == "__main__":
    app.run(debug=True)