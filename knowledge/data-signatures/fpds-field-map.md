---
name: FPDS Field Map — FAR Compliance Artifacts
description: Maps FPDS database fields to the FAR obligations they record; confirms field presence in USAspending bulk CSV; identifies the fraud signal each field enables.
type: field-map
domain: data-signatures
tags: [fpds, fpds-fields, usaspending, extent-competed, reason-for-modification, set-aside-type, number-of-offers, contracting-office, far-compliance-fields]
far_parts: [3, 6, 13, 19, 43, 44]
far_version: "FAC-2025-06"
created: 2026-04-14
last_verified: 2026-04-14
related:
  - "[[usaspending-field-map]]"
  - "[[sam-entity-field-map]]"
  - "[[extent-competed-codes]]"
  - "[[modification-reason-codes]]"
  - "[[coverage-map]]"
---

# FPDS Field Map — FAR Compliance Artifacts

FPDS (Federal Procurement Data System) is the authoritative source for federal contract
transaction data. USAspending.gov consolidates FPDS data and makes it available via bulk
download and API. This note maps the fields most relevant to fraud detection to the FAR
obligations they record.

**Bulk CSV source:** `Contracts_PrimeTransactions_FY{YEAR}.csv` (available at
usaspending.gov/download_center under "Award Data Archive")

---

## Competition Fields (FAR Part 6, Part 13)

| FPDS Field Name | USAspending Bulk CSV Column | API Name | FAR Obligation | Fraud Signal |
|---|---|---|---|---|
| `extentCompeted` | `extent_competed` | `extent_competed` | FAR 6.102, 13.106 | C/G = sole-source flags; A+1 offer = de facto sole source |
| `OtherThanFullAndOpenCompetition` | `other_than_full_and_open_competition` | `other_than_full_and_open_competition` | FAR 6.302 | Human-readable J&A exception description |
| `OtherThanFullAndOpenCompetitionCode` | `other_than_full_and_open_competition_code` | `reasonnotcompeted` | FAR 6.302 | Specific exception cited (UNQ, URG, NS, BND, etc.) |
| `numberOfOffersReceived` | `number_of_offers_received` | `number_of_offers_received` | FAR 6.102 | 0 on A-code = de facto sole source |

**Note on column naming discrepancy:** FPDS documentation calls the exception field
"OtherThanFullAndOpenCompetition"; the USAspending API exposes it as `reasonnotcompeted`;
the bulk CSV uses `other_than_full_and_open_competition_code`. All refer to the same field.

---

## Contract Modification Fields (FAR Part 43)

| FPDS Field | USAspending Bulk CSV | FAR Obligation | Fraud Signal |
|---|---|---|---|
| `reasonForModification` | `action_type` | FAR 43.103 | B = within-scope mod; A = new uncompeted work |
| `modificationNumber` | `modification_number` | FAR 43.101 | "0" or blank = base award; sequence tracks inflation |
| `baseAndAllOptionsValue` | `base_and_all_options_value` | FAR 43.103 | Running total for inflation ratio |
| `obligatedAmount` | `federal_action_obligation` | FAR 32.7 | Per-row value (negative = T4C partial termination) |

---

## Small Business / Set-Aside Fields (FAR Part 19)

| FPDS Field | USAspending Bulk CSV | FAR Obligation | Fraud Signal |
|---|---|---|---|
| `typeOfSetAside` | `type_of_set_aside` | FAR 19.5, 19.8, 19.13, 19.14, 19.15 | Non-blank = set-aside program used |
| `typeOfSetAsideCode` | `type_of_set_aside_code` | FAR 19 | 8A, 8AN, HZC, HZS, SDVOSBC, WOSB, etc. |
| `smallBusiness` | `small_business` | FAR 19.102 | Y/N — self-classified small business |
| `veteranOwnedBusiness` | `veteran_owned_business` | FAR 19.14 | SDVOSB eligibility |
| `sbaBusinessTypeList` | (join to SAM.gov) | FAR 19 | See [[sam-entity-field-map]] |

---

## Contracting Party Identification Fields

| FPDS Field | USAspending Bulk CSV | Fraud Relevance |
|---|---|---|
| `vendorUEI` / `awardeeUEI` | `awardee_uei` | Primary vendor identifier; links to SAM.gov |
| `uniqueAwardKey` | `unique_award_key` | Stable PIID + agency identifier |
| `awardIDPIID` | `award_id_piid` | Contract identifier; groups base + modifications |
| `contractingOfficeCode` | `contracting_office_code` | Identifies contracting office for CO pattern detection |
| `fundingAgencyCode` | `funding_agency_code` | Funding agency (may differ from awarding agency) |
| `contractingOfficerName` | `contracting_officer_name` | Where populated — for revolving door detection |
| `ultimateParentUEI` | (join to SAM.gov) | See [[sam-entity-field-map]] |

---

## Award Date and Value Fields

| FPDS Field | USAspending Bulk CSV | Use in Detection |
|---|---|---|
| `signedDate` | `action_date` | Contract award date; determines applicable SAT |
| `productOrServiceCode` | `product_or_service_code` | PSC code; used for price benchmarking |
| `principalNAICSCode` | `naics_code` | NAICS code; used for size standard lookup |
| `baseTransactionValue` | `current_total_value_of_award` | Contract face value |

---

## Fields NOT in FPDS (Require SAM.gov or Other Source)

The following information relevant to fraud detection is **not** in FPDS/USAspending and
requires separate data sources:

| Data Element | Source |
|---|---|
| SBA certification type and expiration date | SAM.gov Entity API (`sbaBusinessTypeList`) |
| Ultimate parent UEI (corporate hierarchy) | SAM.gov Entity API (`ultimateParentEntityUEI`) |
| Annual revenue (partial — see note) | SAM.gov Entity API (public extract may be blank) |
| Number of employees | SAM.gov Entity API (public extract may be blank) |
| Subaward amounts and subawardee UEI | USAspending Subaward API (separate from prime data) |
| J&A document content | Agency contracting files (FOIA required) |
| Contracting officer employment history | Public records / OPM / LinkedIn (no bulk API) |

---

## Clause Text Retrieval

> **FPDS data dictionary:**
> `https://www.fpds.gov/fpdsng_cms/index.php/en/worksite/58-en/en/worksite/58`
> **USAspending data dictionary:**
> `https://www.usaspending.gov/data-dictionary`
> **USAspending download center:**
> `https://www.usaspending.gov/download_center/award_data_archive`

## Related

- [[usaspending-field-map]] — USAspending-specific field names and bulk CSV structure
- [[sam-entity-field-map]] — SAM.gov API fields for certification and size data
- [[extent-competed-codes]] — A/B/C/D/E/F/G code definitions
- [[modification-reason-codes]] — A–M reason code definitions
