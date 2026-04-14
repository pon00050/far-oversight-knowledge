---
name: USAspending Field Map — Bulk CSV and API
description: USAspending bulk CSV column names (Contracts_PrimeTransactions) and API field names; relationship to FPDS; subaward data fields for passthrough detection.
type: field-map
domain: data-signatures
tags: [usaspending, bulk-csv, contracts-prime-transactions, subawards, fpds, api, award-data-archive, ffata]
far_parts: [4, 6, 13, 19, 43, 44]
far_version: "FAC-2025-06"
created: 2026-04-14
last_verified: 2026-04-14
related:
  - "[[fpds-field-map]]"
  - "[[sam-entity-field-map]]"
  - "[[hook-passthrough]]"
  - "[[hook-scope-creep]]"
---

# USAspending Field Map — Bulk CSV and API

USAspending.gov is the public-facing consolidation of FPDS contract data plus subaward data
(FFATA-mandated). The bulk download (Award Data Archive) provides annual CSV files. The API
provides programmatic access to the same data. Field names differ between the bulk CSV, the
API JSON response, and underlying FPDS documentation — this note maps all three.

---

## Prime Contracts Bulk CSV — Core Fields

**File:** `Contracts_PrimeTransactions_FY{YEAR}_Full.csv`
**Download:** `https://www.usaspending.gov/download_center/award_data_archive`

### Identification

| CSV Column | API Field | FPDS Name | Notes |
|---|---|---|---|
| `award_id_piid` | `piid` | `contractID` | Contract identifier; same PIID groups base + mods |
| `modification_number` | `modification_number` | `modificationNumber` | "0" or blank = base award |
| `unique_award_key` | `generated_unique_award_id` | (USAspending-generated) | Stable cross-year identifier |
| `awardee_uei` | `recipient_uei` | `vendorUEI` | Vendor unique entity identifier (SAM.gov) |
| `awardee_name` | `recipient_name` | `vendorName` | Vendor name at time of award |

### Dates and Values

| CSV Column | API Field | Notes |
|---|---|---|
| `action_date` | `action_date` | Date of this transaction row (base award or modification) |
| `federal_action_obligation` | `federal_action_obligation` | Dollar value of THIS row; negative for T4C partial terminations |
| `current_total_value_of_award` | `current_total_value_of_award` | Running total as of this modification |
| `base_and_all_options_value` | `base_and_all_options_value` | Total potential value including unexercised options |
| `period_of_performance_start_date` | `period_of_performance_start_date` | Contract start |
| `period_of_performance_current_end_date` | `period_of_performance_current_end_date` | Current end date |

### Competition and Award Type

| CSV Column | API Field | FAR Reference | Notes |
|---|---|---|---|
| `extent_competed` | `extent_competed` | FAR 6, 13 | A/B/C/D/E/F/G competition codes |
| `other_than_full_and_open_competition_code` | `reasonnotcompeted` | FAR 6.302 | UNQ/URG/NS/BND/etc. |
| `other_than_full_and_open_competition` | `other_than_full_and_open_competition` | FAR 6.302 | Human-readable description |
| `number_of_offers_received` | `number_of_offers_received` | FAR 6.102 | 0 or 1 on A-code = de facto sole source |
| `action_type` | `action_type` | FAR 43.103 | A–M modification reason codes |
| `type_of_contract` | `type_of_contract` | FAR Part 16 | FFP/T&M/CPFF/etc. — use to filter R&D false positives |

### Set-Aside and Small Business

| CSV Column | API Field | FAR Reference | Notes |
|---|---|---|---|
| `type_of_set_aside` | `type_of_set_aside` | FAR 19 | Human-readable set-aside description |
| `type_of_set_aside_code` | `type_of_set_aside_code` | FAR 19 | 8A/8AN/HZC/SDVOSBC/WOSB/etc. |
| `small_business` | `small_business` | FAR 19.102 | Y/N |
| `naics_code` | `naics_code` | FAR 19 | 6-digit NAICS for size standard lookup |

### Agency and Office

| CSV Column | API Field | Notes |
|---|---|---|
| `funding_agency_code` | `funding_agency_code` | 4-digit agency code (funding agency) |
| `funding_sub_agency_code` | `funding_sub_agency_code` | Sub-agency/component |
| `contracting_agency_code` | `awarding_agency_code` | Awarding agency (may differ from funding) |
| `contracting_office_code` | `awarding_office_code` | Contracting office — use for CO-pattern detection |

---

## USAspending Subaward Data

**API:** `https://api.usaspending.gov/api/v2/subawards/`
**Bulk download:** Available in the same Award Data Archive for subaward CSV files

Subaward data is mandated by the Federal Funding Accountability and Transparency Act (FFATA,
2 CFR 170). Primes must report first-tier subawards ≥ $30,000 on contracts ≥ $750,000.

### Subaward Key Fields

| API Field | Notes |
|---|---|
| `prime_award_unique_key` | Links subaward to its prime contract |
| `subaward_number` | Subaward identifier |
| `subaward_amount` | Dollar value of the subaward |
| `subawardee_name` | Subcontractor name |
| `subawardee_uei` | Subcontractor SAM.gov UEI — link to SAM.gov for size classification |
| `period_of_performance_start_date` | Subaward period start |
| `description` | Description of subcontracted work |

**Pass-through detection join:**
```
prime_contract  →  subaward records  →  SAM.gov entity (subawardee_uei)
                                         ↳ businessTypeList → is subawardee large?
```

---

## Data Availability by Fiscal Year

- **FY2000–present:** Available in bulk CSV download
- **Modification history:** Each modification is a separate row; reconstruct chain by
  grouping on `award_id_piid` and sorting by `modification_number`
- **Subaward data:** Available from FY2010 forward (FFATA effective); quality improves
  in more recent years as compliance with reporting requirements increased
- **UEI transition:** Vendors transitioned from DUNS to UEI in April 2022. Pre-2022 data
  has `awardee_uei` field populated with UEI for most entities (backfilled); some older
  records may only have DUNS. Use both fields when matching historical data.

---

## Clause Text Retrieval

> **USAspending API documentation:**
> `https://api.usaspending.gov/docs/intro-tutorial`
> **USAspending data dictionary:**
> `https://www.usaspending.gov/data-dictionary`
> **Award Data Archive (bulk CSV downloads):**
> `https://www.usaspending.gov/download_center/award_data_archive`
> **FFATA subaward reporting requirements:**
> `https://www.ecfr.gov/current/title-2/subtitle-A/chapter-I/part-170`

## Related

- [[fpds-field-map]] — FPDS naming conventions and fields not in USAspending
- [[sam-entity-field-map]] — SAM.gov fields required to complete certification checks
- [[hook-passthrough]] — how subaward fields are used in pass-through detection
- [[hook-scope-creep]] — how modification fields are used in amendment chain reconstruction
