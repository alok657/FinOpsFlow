
# Cloud Cost Anomaly Detection Setup

## 1. Overview

This module prepares daily cloud spending data from the unified billing dataset and applies machine learning techniques to identify unusual spending patterns across AWS and Azure.

## 2. Data Preparation

The unified billing dataset was used as the primary input.

**Input file:**
`data/processed/unified_cloud_billing.parquet`

A Python script was created to aggregate cloud spending by provider and date.

**Script:**
`src/prepare_daily_cloud_spend.py`

The aggregation calculates:
- Cloud provider
- Usage date
- Total daily cloud cost
- Distinct resource count

**Output file:**
`data/processed/daily_cloud_spend.csv`

### Dataset Summary

- AWS records: 100,000
- Azure records: 100,000
- Active date range: June 15, 2026 – December 11, 2026
- Daily aggregated records: 360
- AWS daily records: 180
- Azure daily records: 180

## 3. Anomaly Detection Model

The Isolation Forest algorithm from Scikit-learn was implemented to identify unusual daily spending patterns.

**Script:**
`src/detect_cost_anomalies.py`

### Features Used

- Daily cloud cost
- Resource count
- Day of week
- Day of month

### Model Configuration

- Algorithm: Isolation Forest
- Number of estimators: 100
- Contamination: 0.05
- Random state: 42

Separate models were applied to AWS and Azure data.

## 4. Detection Results

The model processed 360 daily records.

| Classification | Records |
|---|---:|
| Normal | 342 |
| Anomaly | 18 |
| Total | 360 |

Provider-wise results:

| Provider | Normal | Anomalies |
|---|---:|---:|
| AWS | 171 | 9 |
| Azure | 171 | 9 |

**Output file:**
`data/processed/cloud_cost_anomalies.csv`

## 5. Dependencies

The following Python libraries were used:

- Pandas
- DuckDB
- Scikit-learn
- Requests

Flask was also installed for the custom webhook receiver.

## 6. Implementation Notes and Limitations

The current unified dataset contains 100,000 distinct ResourceIds for each cloud provider. Therefore, it does not provide repeated historical daily observations for individual resources.

The current anomaly detection model identifies unusual provider-level daily spending patterns. Its flagged records should be treated as potential anomalies, not confirmed overspending incidents.

Resource-level historical spike detection requires suitable repeated resource-level billing observations.

## 7. Files Created

- `src/prepare_daily_cloud_spend.py`
- `src/detect_cost_anomalies.py`
- `data/processed/daily_cloud_spend.csv`
- `data/processed/cloud_cost_anomalies.csv`

