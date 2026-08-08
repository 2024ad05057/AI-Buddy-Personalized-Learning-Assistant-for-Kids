import csv
import os
from datetime import datetime

LOG_FOLDER = "logs"
LOG_FILE = os.path.join(LOG_FOLDER, "usage_log.csv")

os.makedirs(LOG_FOLDER, exist_ok=True)

if not os.path.exists(LOG_FILE):
    with open(LOG_FILE, "w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow([
            "Timestamp",
            "Feature",
            "Prompt",
            "Response Time",
            "Status"
        ])


def log_usage(feature, prompt, response_time, status):

    with open(LOG_FILE, "a", newline="") as file:

        writer = csv.writer(file)

        writer.writerow([
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            feature,
            prompt,
            round(response_time,2),
            status
        ])