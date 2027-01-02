
# Cloud Cost Anomaly Detection – Validation Report

## 1. Objective

The objective of this validation is to evaluate the Isolation Forest model implemented for identifying unusual daily cloud spending patterns across AWS and Azure.

## 2. Model Configuration

The model uses the Scikit-learn Isolation Forest algorithm.

| Parameter | Configuration |
|---|---|
| Algorithm | Isolation Forest |
| Estimators | 100 |
| Contamination | 0.05 |
| Random State | 42 |
| Model Strategy | Separate model for each cloud provider |

## 3. Input Features

The following features were used:

- Daily cloud cost
- Resource count
- Day of week
- Day of month

## 4. Overall Validation Results

The model processed 360 daily spending records.

| Classification | Records |
|---|---:|
| Normal | 342 |
| Anomaly | 18 |
| Total | 360 |

### Provider-wise Results

| Provider | Normal | Anomalies |
|---|---:|---:|
| AWS | 171 | 9 |
| Azure | 171 | 9 |

## 5. Significant Anomaly Observations

The following records had the lowest anomaly scores among the detected anomalies.

| Provider | Date | Daily Cost ($) | Anomaly Score |
|---|---|---:|---:|
| AWS | 2026-11-18 | 10,338.59 | -0.164368 |
| Azure | 2026-07-05 | 6,413.37 | -0.089783 |
| AWS | 2026-10-15 | 4,029.92 | -0.072914 |
| Azure | 2026-08-16 | 6,345.87 | -0.059935 |
| AWS | 2026-09-06 | 5,609.19 | -0.055272 |
| AWS | 2026-08-03 | 4,312.17 | -0.046656 |

## 6. Interpretation

The model identified unusual daily spending patterns in both cloud providers.

The AWS record dated November 18, 2026, had the lowest anomaly score and the highest daily spending value among the listed anomalies.

The model also identified unusually low spending values. Therefore, an anomaly does not necessarily indicate overspending or a confirmed billing incident.

A negative anomaly score indicates an observation classified as an anomaly by the Isolation Forest model. More negative scores represent observations farther from the model's normal region.

## 7. Validation Output

**Generated output file:**

`data/processed/cloud_cost_anomalies.csv`

The output contains:

- Cloud provider
- Usage date
- Daily cloud cost
- Resource count
- Date-based features
- Anomaly prediction
- Anomaly score
- Anomaly status

## 8. Limitations

- The model identifies provider-level daily spending anomalies, not confirmed resource-level incidents.
- The current dataset does not contain repeated historical daily observations for individual ResourceIds.
- The contamination parameter of 0.05 controls the expected proportion of anomalies.
- Detected anomalies require further investigation before being treated as actual billing problems.

## 9. Conclusion

The Isolation Forest implementation successfully processed the available AWS and Azure daily spending records and identified unusual spending patterns.

The model output and provider-wise results were validated successfully. The generated anomaly dataset can be used as an input for subsequent alerting and cloud cost monitoring workflows.

## Webhook Alert Delivery Verification

The webhook alert delivery pipeline was tested successfully using a local Flask receiver.

- Total anomaly alerts sent: 18
- AWS alerts: 9
- Azure alerts: 9
- Successful HTTP responses: 18
- Failed alerts: 0
- Receiver endpoint: http://127.0.0.1:5000/webhook
- Alert logs saved in: logs/anomaly_alerts.log

Each alert included the cloud provider, usage date, daily cloud cost, resource count, and anomaly score.

The receiver successfully accepted and logged all 18 alerts.

Note: The local Flask development server was used for testing. Production deployment requires a production WSGI server.