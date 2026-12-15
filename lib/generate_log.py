
from datetime import datetime


def generate_log(data):
    """Generate a log summary and save it to a file."""

    if not isinstance(data, list):
        raise ValueError("Log data must be a list.")

    filename = f"log_{datetime.now().strftime('%Y%m%d')}.txt"

    with open(filename, "w") as file:
        for entry in data:
            file.write(f"{entry}\n")

    print(f"Log written to {filename}")

    return filename
