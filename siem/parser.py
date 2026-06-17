import re


def parse_logs(log_lines):
    """
    Converts raw log lines into structured dictionaries.
    """

    parsed_logs = []

    pattern = re.compile(
        r"(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) "
        r"(\S+) user=(\S+) ip=(\S+)"
    )

    for line in log_lines:
        match = pattern.match(line)

        if match:
            timestamp, event, user, ip = match.groups()

            parsed_logs.append({
                "timestamp": timestamp,
                "event": event,
                "user": user,
                "ip": ip
            })

    return parsed_logs