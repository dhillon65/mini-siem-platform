# Mini SIEM Platform

A Security Information and Event Management (SIEM) platform built with Python, Flask, SQLite, and Chart.js.

---

## Features

### Log Collection
- Read security logs from files
- Structured event parsing

### Event Correlation
- Detect brute-force login attacks
- Security event analysis

### Alert Generation
- High severity alerts
- JSON alert storage

### Dashboard
- SOC-style monitoring interface
- Security metrics visualization
- Chart.js analytics

### Database
- SQLite log storage
- Alert tracking

---

## Technologies Used

- Python
- Flask
- SQLite
- Bootstrap 5
- Chart.js

---

## Project Structure

```text
mini-siem-platform/
│
├── app.py
├── requirements.txt
├── README.md
│
├── database/
├── logs/
├── alerts/
├── templates/
├── static/
├── siem/
└── tests/
```

---

## Installation

### Clone Repository

```bash
git clone https://github.com/dhillon65/mini-siem-platform

cd mini-siem-platform
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate

Windows:

```bash
venv\Scripts\activate
```

Linux/Mac:

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Run Application

```bash
python app.py
```

Open:

```text
http://127.0.0.1:5000
```

---

## Run Tests

```bash
python -m unittest tests/test_correlation.py
```

---

## Screenshots

### Dashboard

Add screenshot here:

```text
screenshots/dashboard.png
```

### Alerts

Add screenshot here:

```text
screenshots/alerts.png
```

---

## Future Enhancements

- Real-time monitoring
- GeoIP attack mapping
- MITRE ATT&CK integration
- Email notifications
- Threat Intelligence feeds
- User authentication
- PDF reports
- Docker deployment

---

## Author

Satnam Singh

Cybersecurity & SOC Analyst Portfolio Project