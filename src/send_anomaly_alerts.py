
import os
import pandas as pd
import requests
from pathlib import Path

# Project paths
PROJECT_ROOT = Path(__file__).resolve().parent.parent

input_file = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "cloud_cost_anomalies.csv"
)

# Read webhook URL securely from environment variable
webhook_url = os.getenv("FINOPSFLOW_WEBHOOK_URL")

if not webhook_url:
    print("Webhook URL not configured.")
    print("Set FINOPSFLOW_WEBHOOK_URL before sending alerts.")
    raise SystemExit(1)

# Load anomaly results
df = pd.read_csv(input_file)

anomalies = df[df["anomaly_status"] == "Anomaly"]

if anomalies.empty:
    print("No anomalies detected. No alerts sent.")
    raise SystemExit(0)

# Prepare and send alerts
for _, row in anomalies.iterrows():

    message = {
        "text": (
            "FinOpsFlow Cloud Cost Anomaly Alert\n"
            f"Provider: {row['CloudProvider']}\n"
            f"Date: {row['usage_date']}\n"
            f"Daily Cost: ${row['daily_cloud_cost']:.2f}\n"
            f"Resources: {row['resource_count']}\n"
            f"Anomaly Score: {row['anomaly_score']:.6f}"
        )
    }

    try:
        response = requests.post(
            webhook_url,
            json=message,
            timeout=15
        )

        response.raise_for_status()

        print(
            f"Alert sent: {row['CloudProvider']} "
            f"{row['usage_date']}"
        )

    except requests.RequestException as error:
        print(
            f"Alert failed for {row['CloudProvider']} "
            f"{row['usage_date']}: {error}"
        )

print("\nWebhook alert processing completed.")
print("Total anomalies processed:", len(anomalies))
