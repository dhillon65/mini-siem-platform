import sqlite3
import os


DB_PATH = "database/siem.db"


def get_connection():
    os.makedirs("database", exist_ok=True)

    return sqlite3.connect(DB_PATH)


def init_db():
    """
    Create required tables
    """

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS logs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        timestamp TEXT,
        event TEXT,
        user TEXT,
        ip TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS alerts (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        alert_type TEXT,
        severity TEXT,
        source_ip TEXT,
        count INTEGER
    )
    """)

    conn.commit()
    conn.close()


def insert_log(log):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO logs
    (timestamp, event, user, ip)
    VALUES (?, ?, ?, ?)
    """, (
        log["timestamp"],
        log["event"],
        log["user"],
        log["ip"]
    ))

    conn.commit()
    conn.close()


def insert_alert(alert):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO alerts
    (alert_type, severity, source_ip, count)
    VALUES (?, ?, ?, ?)
    """, (
        alert["alert_type"],
        alert["severity"],
        alert["source_ip"],
        alert["count"]
    ))

    conn.commit()
    conn.close()


def get_log_count():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM logs")
    count = cursor.fetchone()[0]

    conn.close()

    return count


def get_alert_count():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM alerts")
    count = cursor.fetchone()[0]

    conn.close()

    return count


def get_all_alerts():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT alert_type, severity, source_ip, count
    FROM alerts
    """)

    rows = cursor.fetchall()

    conn.close()

    return rows


def get_all_logs():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT timestamp, event, user, ip
    FROM logs
    """)

    rows = cursor.fetchall()

    conn.close()

    return rows