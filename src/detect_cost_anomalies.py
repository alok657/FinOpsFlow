
import pandas as pd
from pathlib import Path
from sklearn.ensemble import IsolationForest

# Project paths
PROJECT_ROOT = Path(__file__).resolve().parent.parent

input_file = PROJECT_ROOT / "data" / "processed" / "daily_cloud_spend.csv"
output_file = PROJECT_ROOT / "data" / "processed" / "cloud_cost_anomalies.csv"

# Load daily spending data
df = pd.read_csv(input_file, parse_dates=["usage_date"])

# Prepare date-based features
df["day_of_week"] = df["usage_date"].dt.day_of_week
df["day_of_month"] = df["usage_date"].dt.day

features = [
    "daily_cloud_cost",
    "resource_count",
    "day_of_week",
    "day_of_month"
]

results = []

# Train a separate model for each cloud provider
for provider in df["CloudProvider"].unique():

    provider_data = df[df["CloudProvider"] == provider].copy()

    model = IsolationForest(
        n_estimators=100,
        contamination=0.05,
        random_state=42
    )

    model.fit(provider_data[features])

    provider_data["anomaly_prediction"] = model.predict(
        provider_data[features]
    )

    provider_data["anomaly_score"] = model.decision_function(
        provider_data[features]
    )

    provider_data["anomaly_status"] = provider_data[
        "anomaly_prediction"
    ].map({
        1: "Normal",
        -1: "Anomaly"
    })

    results.append(provider_data)

# Combine provider results
final_df = pd.concat(results, ignore_index=True)

final_df = final_df.sort_values(
    ["usage_date", "CloudProvider"]
)

# Save results
final_df.to_csv(output_file, index=False)

print("Cloud cost anomaly detection completed!")
print("Total records:", len(final_df))
print("Anomalies detected:",
      (final_df["anomaly_status"] == "Anomaly").sum())
print("Normal records:",
      (final_df["anomaly_status"] == "Normal").sum())
print("Saved at:", output_file)

print("\nAnomaly summary:")
print(
    final_df.groupby(
        ["CloudProvider", "anomaly_status"]
    ).size().to_string()
)
