import unittest
from siem.correlation_engine import detect_brute_force


class TestCorrelationEngine(unittest.TestCase):

    def test_brute_force_detection(self):

        logs = [

            {
                "timestamp": "2026-06-16 10:00:00",
                "event": "LOGIN_FAILED",
                "user": "admin",
                "ip": "192.168.1.10"
            },

            {
                "timestamp": "2026-06-16 10:01:00",
                "event": "LOGIN_FAILED",
                "user": "admin",
                "ip": "192.168.1.10"
            },

            {
                "timestamp": "2026-06-16 10:02:00",
                "event": "LOGIN_FAILED",
                "user": "admin",
                "ip": "192.168.1.10"
            },

            {
                "timestamp": "2026-06-16 10:03:00",
                "event": "LOGIN_FAILED",
                "user": "admin",
                "ip": "192.168.1.10"
            },

            {
                "timestamp": "2026-06-16 10:04:00",
                "event": "LOGIN_FAILED",
                "user": "admin",
                "ip": "192.168.1.10"
            }

        ]

        alerts = detect_brute_force(logs)

        self.assertEqual(len(alerts), 1)
        self.assertEqual(alerts[0]["alert_type"], "BRUTE_FORCE")


if __name__ == "__main__":
    unittest.main()