
=================================================================
FINOPSFLOW - MID REVIEW NORMALIZATION AUDIT
=================================================================
Generated: 2026-12-24 20:26:52
Data type: Synthetic AWS and Azure billing datasets

=================================================================
1. SOURCE AND NORMALIZED RECORD COUNTS
=================================================================
AWS: source=100000, normalized=100000, count_match=PASS
Azure: source=100000, normalized=100000, count_match=PASS

=================================================================
2. COMMON SCHEMA AND DATA TYPE COMPARISON
=================================================================
BillingPeriodStart: AWS=TIMESTAMP, Azure=TIMESTAMP, PASS
BillingPeriodEnd: AWS=TIMESTAMP, Azure=TIMESTAMP, PASS
ChargePeriodStart: AWS=TIMESTAMP, Azure=TIMESTAMP, PASS
ChargePeriodEnd: AWS=TIMESTAMP, Azure=TIMESTAMP, PASS
BillingAccountId: AWS=VARCHAR, Azure=VARCHAR, PASS
SubAccountId: AWS=VARCHAR, Azure=VARCHAR, PASS
ServiceName: AWS=VARCHAR, Azure=VARCHAR, PASS
ResourceId: AWS=VARCHAR, Azure=VARCHAR, PASS
ConsumedQuantity: AWS=DECIMAL(18,6), Azure=DECIMAL(18,6), PASS
ConsumedUnit: AWS=VARCHAR, Azure=VARCHAR, PASS
BillingCurrency: AWS=VARCHAR, Azure=VARCHAR, PASS
RegionName: AWS=VARCHAR, Azure=VARCHAR, PASS
BilledCostCandidate: AWS=DECIMAL(18,6), Azure=DECIMAL(18,6), PASS
EffectiveCostCandidate: AWS=DECIMAL(18,6), Azure=DECIMAL(18,6), PASS
ChargeCategoryCandidate: AWS=VARCHAR, Azure=VARCHAR, PASS
ChargeClassCandidate: AWS=VARCHAR, Azure=VARCHAR, PASS
ServiceCategoryCandidate: AWS=VARCHAR, Azure=VARCHAR, PASS
COMMON DATA TYPES: PASS

=================================================================
3. EC2 AND VM RECORD VALIDATION
=================================================================

AWS EC2
 Records  UniqueResources  Currencies  ServiceCategories  MissingResource  MissingQuantity  MissingCurrency  MissingCost  MissingBillingAccount  MissingChargeClass  NegativeBilled  NegativeEffective  BilledTotal  EffectiveTotal
   29973            29973           1                  1                0                0                0            0                  29973               29973            1339               1339    371814.73       371814.73

Azure VM
 Records  UniqueResources  Currencies  ServiceCategories  MissingResource  MissingQuantity  MissingCurrency  MissingCost  MissingBillingAccount  MissingChargeClass  NegativeBilled  NegativeEffective  BilledTotal  EffectiveTotal
   29908            29908           1                  1                0                0                0            0                      0               29908            1644                  0    392359.36       413311.22

=================================================================
4. AWS ACCOUNT MAPPING
=================================================================
 Records  UsageAccounts  MissingUsageAccount
  100000              3                    0
Finding: usage account is a SubAccountId candidate.
Parent BillingAccountId is not established by this source.

=================================================================
5. AZURE COST SEMANTICS
=================================================================
ChargeType and PricingModel comparison:
ChargeType PricingModel  Records  BilledCost  CalculatedCost  Difference
    Credit     OnDemand     2726    -2566.36        28768.69    31335.04
    Credit  Reservation      457     -375.87         4261.93     4637.80
    Credit  SavingsPlan      318     -244.00         2862.69     3106.69
  Purchase     OnDemand     2661    23426.42        28407.44     4981.02
  Purchase  Reservation      486     4194.65         4453.66      259.01
  Purchase  SavingsPlan      325     3275.72         3512.38      236.65
    Refund     OnDemand     1537     -748.69        16570.37    17319.06
    Refund  Reservation      277     -108.64         2412.50     2521.14
    Refund  SavingsPlan      181      -69.35         1610.60     1679.95
     Usage     OnDemand    71319   748346.14       743831.72    -4514.42
     Usage  Reservation    11576   106414.59       105685.50     -729.09
     Usage  SavingsPlan     8137    74511.65        74186.30     -325.35

Usage formula tolerance check:
 UsageRecords  MatchingWithin001
        91032              90875

=================================================================
6. CHARGE AND SERVICE CATEGORY DISTRIBUTIONS
=================================================================

AWS ChargeCategory:
ChargeCategoryCandidate  Records
             Adjustment     4528
                 Credit     1988
                    Tax     1525
                  Usage    91959
AWS ServiceCategory:
ServiceCategoryCandidate  Records
                 Compute    47953
               Databases    23902
                 Storage    18101
                     Web    10044

Azure ChargeCategory:
ChargeCategoryCandidate  Records
             Adjustment     1995
                 Credit     3501
               Purchase     3472
                  Usage    91032
Azure ServiceCategory:
ServiceCategoryCandidate  Records
                 Compute    29908
              Containers     9770
               Databases    26248
              Networking     9957
              Serverless     8036
                 Storage    16081

=================================================================
7. UNIFIED DATASET VALIDATION
=================================================================
CloudProvider  Records  BilledCost  MissingBilledCost
          AWS   100000   905708.97                  0
        Azure   100000   956056.26                  0

=================================================================
8. AUDIT FINDINGS AND LIMITATIONS
=================================================================
- AWS EC2 and Azure VM share the inspected normalized field structure.
- AWS BillingAccountId is unavailable in the inspected source.
- AWS usage account ID is a SubAccountId candidate, not a proven parent account.
- Azure Usage cost formula is within $0.01 for most, but not all, records.
- Azure Credit, Refund and Purchase require separate cost semantics.
- ChargeClass is NULL because correction evidence is unavailable.
- Cost reconciliation is source-to-output validation, not invoice validation.
- Datasets are synthetic, not live provider billing exports.
- Candidate field mappings do not establish full FOCUS compliance.

AUDIT CONCLUSION:
Structural and data-quality checks have been performed.
Cost semantics and official FOCUS conformance still require review.
This report does NOT certify full FOCUS compliance.