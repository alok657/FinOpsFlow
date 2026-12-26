# FinOpsFlow - Mid-Project Review
## Task 1: Normalization Audit - Final Report

Generated: 2026-12-25T21:21:49

### 1. Dataset
- AWS source and normalized records: 100,000
- Azure source and normalized records: 100,000
- Unified dataset: 200,000
- AWS EC2 records: 29,973
- Azure Virtual Machines records: 29,908

### 2. Structural validation
- AWS record count: PASS
- Azure record count: PASS
- Unified record count: PASS
- 18 shared field data types: MATCH
- BilledCost reconciliation: PASS
- Unified provider identification: PASS
- Unified billing period, currency and cost NULL checks: PASS

### 3. ServiceCategory
Azure Containers and Serverless categories were mapped to Compute.
Final Azure categories:
- Compute: 47,714
- Databases: 26,248
- Networking: 9,957
- Storage: 16,081

### 4. Documented source and semantic limitations
- AWS BillingAccountId is unavailable in the source dataset.
- AWS ChargeClass is NULL because correction evidence is unavailable.
- Azure ChargeClass is NULL; correction semantics require source evidence.
- Azure EffectiveCost semantics for Credit, Refund and Purchase remain unverified.
- Azure Usage calculation has 157 rows outside the $0.01 tolerance.
- AWS EffectiveCost calculation uses the available reservation and savings plan source fields, but invoice-level amortization is not independently verified.
- Synthetic datasets cannot establish reconciliation against actual provider invoices.
- Several official FOCUS 1.0 columns are not mapped in the current project schema.

### 5. Final status
Structural normalization checks: COMPLETED.
Semantic cost validation: PARTIALLY VERIFIED.
FOCUS 1.0 full conformance: NOT CERTIFIED.

Overall: Normalization Audit completed with documented exceptions.
