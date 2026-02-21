from datetime import datetime


def convert_to_timestamp(date_string: str) -> int:
    """
    Converts 'YYYY-MM-DD HH:MM:SS' to Unix timestamp (int)
    """
    dt = datetime.strptime(date_string, "%Y-%m-%d %H:%M:%S")
    return int(dt.timestamp())