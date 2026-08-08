import csv
import os
from datetime import datetime

LOG_FILE = "logs/usage_log.csv"

# Create logs folder
os.makedirs("logs", exist_ok=True)

# Create CSV if it doesn't exist
if not os.path.exists(LOG_FILE):
    with open(LOG_FILE, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([
            "Timestamp",
            "Feature",
            "User Input",
            "Response Time (sec)",
            "Status"
        ])


def log_usage(feature, user_input, response_time, status="Success"):
    with open(LOG_FILE, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            feature,
            user_input,
            round(response_time, 2),
            status
        ])  