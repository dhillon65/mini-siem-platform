def collect_logs(log_file):
    """
    Reads logs from a text file.
    Returns a list of log lines.
    """

    try:
        with open(log_file, "r") as file:
            return [line.strip() for line in file if line.strip()]
    except FileNotFoundError:
        print(f"[ERROR] Log file not found: {log_file}")
        return []