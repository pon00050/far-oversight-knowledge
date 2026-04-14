---
name: SAM.gov Entity API Field Map
description: SAM.gov Entity Management API v3 fields for certification type/expiration, size classification, corporate hierarchy, and self-reported financials; public extract limitations.
type: field-map
domain: data-signatures
tags: [sam-gov, sam-entity-api, sba-business-type, certification-expiration, ultimate-parent, small-business-size, entity-extract, uei, public-extract-limitation]
far_parts: [4, 19]
far_version: "FAC-2025-06"
created: 2026-04-14
last_verified: 2026-04-14
related:
  - "[[fpds-field-map]]"
  - "[[usaspending-field-map]]"
  - "[[certification-obligations]]"
  - "[[size-standards]]"
  - "[[hook-certification-fraud]]"
  - "[[hook-passthrough]]"
---

# SAM.gov Entity API Field Map

SAM.gov is the System for Award Management, the authoritative source for vendor registration,
SBA certification status, and exclusion/debarment records. The Entity Management API v3 provides
programmatic access to entity data.

**Base URL:** `https://api.sam.gov/entity-information/v3/entities`
**Authentication:** Free API key required (register at api.sam.gov); 1,000 requests/day
**Bulk extract:** Monthly full entity extract available; date-stamped files for historical analysis

---

## Registration and Identity Fields

| API Field Path | Description | Fraud Relevance |
|---|---|---|
| `entityRegistration.ueiSAM` | Unique Entity Identifier (SAM.gov) | Primary key for joins to FPDS/USAspending |
| `entityRegistration.cageCode` | CAGE Code (DOD supplier identifier) | Alternate identifier for DOD contracts |
| `entityRegistration.registrationExpirationDate` | SAM.gov registration expiration | Award after expiration = inactive vendor |
| `entityRegistration.entityName` | Legal entity name at registration | Cross-check against FPDS awardee name |
| `entityRegistration.purposeOfRegistration` | Z1 = contracts; Z2 = grants + contracts | Verify vendor registered for contract awards |

---

## SBA Certification Fields

| API Field Path | Type Code | Program | Fraud Relevance |
|---|---|---|---|
| `assertions.goodsAndServices.sbaBusinessTypeList[].type` | A6 | 8(a) Business Development | Certification type identifier |
| `assertions.goodsAndServices.sbaBusinessTypeList[].expirationDate` | (date) | Any SBA program | Key: compare to FPDS `action_date` |
| `assertions.goodsAndServices.sbaBusinessTypeList[].certificationEntryDate` | (date) | Any SBA program | When certification was obtained |

**SBA type codes relevant to fraud detection:**

| Code | Program | Set-Aside Codes in FPDS |
|---|---|---|
| A6 | 8(a) Business Development | 8A, 8AN |
| QF | HUBZone | HZC, HZS |
| A2 | Women-Owned Small Business | WOSB |
| QE | Economically Disadvantaged WOSB | EDWOSB |
| QA | Service-Disabled Veteran-Owned Small Business | SDVOSBC, SDVOSBS |
| 2X | Small Business (self-certified) | SBA, SBP |

**Primary fraud detection check:**
```
certification_type = match sbaBusinessTypeList[x].type to FPDS type_of_set_aside_code
expiration_date    = sbaBusinessTypeList[x].expirationDate for that type
award_date         = FPDS action_date

Flag if expiration_date < award_date AND certification_type matches set_aside_type
```

---

## Size Classification Fields

| API Field Path | Description | Fraud Relevance |
|---|---|---|
| `assertions.goodsAndServices.selfCertifiedSmallBusiness` | true/false self-certification | Vendor claims small status |
| `coreData.businessTypes.businessTypeList[].type` | Business type codes | Includes "2X" for small, "2S" for large |
| `coreData.businessTypes.businessTypeList[].description` | Human-readable type description | "Small Business", "Other Than Small Business", etc. |

**Important distinction:** `selfCertifiedSmallBusiness` is a blanket self-declaration.
Actual eligibility for a specific set-aside program requires the matching SBA program
certification in `sbaBusinessTypeList`, not just the self-certification flag.

---

## Corporate Hierarchy Fields

| API Field Path | Description | Fraud Relevance |
|---|---|---|
| `entityRegistration.immediateParentEntity.ueiSAM` | Immediate parent UEI | Direct parent company |
| `entityRegistration.highestLevelOwnerEntity.ueiSAM` | Ultimate parent UEI | Top-level corporate owner |
| `entityRegistration.highestLevelOwnerEntity.legalBusinessName` | Ultimate parent name | If different entity: potential affiliate |

**Affiliate fraud detection:**
```
ultimate_parent_uei = highestLevelOwnerEntity.ueiSAM

If ultimate_parent_uei ≠ vendor_uei:
  Look up parent entity in SAM.gov
  Check parent businessTypeList for "Other Than Small Business"
  If parent is large AND vendor receives set-aside contracts:
    → Flag for ostensible subcontractor / affiliate size analysis
```

---

## Self-Reported Financial Fields (Public Extract Limitation)

| API Field | Description | Availability |
|---|---|---|
| `assertions.goodsAndServices.numberOfEmployees` | Self-reported employee count | PUBLIC extract: populated for some entities |
| `assertions.goodsAndServices.annualRevenue` | Self-reported annual revenue | **PUBLIC extract: often blank; available in FOUO extract only** |

**Critical limitation:** The `annualRevenue` field is a recurring data quality issue. Many
entities do not populate it in SAM.gov, and the public extract does not always include it
even when populated. Revenue-based size standard checks are therefore limited to:
1. Self-reported values where present (unreliable for fraud detection — fraudsters won't self-report)
2. Proxy indicators (5-year USAspending award trajectory)
3. External data sources (D&B, corporate filings, SBA audit results)

The `numberOfEmployees` field is somewhat more reliably populated but is also self-reported.

---

## FAPIIS — Performance and Integrity Information

SAM.gov also hosts FAPIIS (Federal Awardee Performance and Integrity Information System),
accessible through the same API via the `repsAndCerts` section and separate endpoints.

FAPIIS contains:
- Terminations for cause
- Administrative agreements
- Defective pricing determinations
- Contractor debarment and suspension

For fraud detection: cross-reference vendor UEI against FAPIIS before characterizing a
finding as "no prior investigation" — FAPIIS may show prior enforcement action.

**FAPIIS query endpoint:** `https://api.sam.gov/entity-information/v3/entities?ueiSAM={UEI}&includeSections=integrityInformation`

---

## Bulk Extract vs. API

| Method | Use Case | Rate Limit | Currency |
|---|---|---|---|
| **SAM.gov monthly bulk extract** | Batch processing of many UEIs | No per-request limit | Monthly snapshot |
| **API (per-entity)** | Real-time lookups; certification expiration checks | 1,000 req/day (public key) | Current as of API call |
| **Hybrid: extract for primary, API for misses** | Best for detection pipelines | Extract: none; API: 1,000/day | Extract: monthly; API: current |

Monthly bulk extracts accumulate as date-stamped files — maintaining a rolling archive enables
point-in-time certification status for historical contract analysis.

---

## Clause Text Retrieval

> **SAM.gov Entity Management API documentation:**
> `https://open.gsa.gov/api/entity-api/`
> **SAM.gov FAPIIS:**
> `https://sam.gov/fapiis`
> **SAM.gov bulk data extract:**
> `https://sam.gov/data-services/Entity%20Management/Public`

## Related

- [[certification-obligations]] — recertification triggers and expiration rules
- [[size-standards]] — SBA NAICS size standard API
- [[fpds-field-map]] — FPDS fields that join to SAM.gov via UEI
- [[hook-certification-fraud]] — how these fields are used in expiration detection
- [[hook-passthrough]] — how ultimate parent fields are used in affiliate detection
