---
name: SBA Size Standards
description: SBA NAICS-specific size standards for small business eligibility; revenue vs. employee metrics; 5-year trailing average; affiliate aggregation rule; SBA JSON API access.
type: context
domain: small-business
tags: [sba, size-standards, naics, small-business, affiliate-aggregation, revenue-threshold, employee-threshold, sba-api]
far_parts: [19]
far_version: "FAC-2025-06"
created: 2026-04-14
last_verified: 2026-04-14
related:
  - "[[set-aside-programs]]"
  - "[[certification-obligations]]"
  - "[[hook-certification-fraud]]"
  - "[[sam-entity-field-map]]"
---

# SBA Size Standards

SBA assigns a size standard to every 6-digit NAICS code. The size standard defines the
maximum a business can be and still qualify as "small" for federal procurement purposes.
Exceeding the applicable size standard while continuing to receive set-aside awards is
fraud under the False Claims Act (31 U.S.C. § 3729).

---

## Size Metric Types

SBA uses two types of metrics:

**Revenue-based standards:** Average annual receipts over the past **5 fiscal years**, including
receipts of all affiliated entities. Common range: $7.5M–$47M depending on NAICS code.

**Employee-based standards:** Average number of employees over the past **24 months**, including
employees of all affiliated entities. Common range: 500–1,500 employees for manufacturing;
some specialized sectors up to 3,000.

---

## Affiliate Aggregation Rule

The size calculation is NOT just the prime contractor's own revenue or employees. SBA's
affiliation rules (13 CFR 121.103) require aggregating the prime with all affiliated entities:

- Businesses under common ownership or control (>50% ownership)
- Businesses with common management
- Businesses with an identity of interest (family members, close business relationships)
- The large-business parent of a nominally small subsidiary

**Key fraud pattern:** A large parent company creates a small subsidiary, nominally controlled
by a qualifying individual. The subsidiary bids on set-aside contracts. But because the
subsidiary is affiliated with the large parent, the affiliate aggregation rule may make the
subsidiary "other than small" — rendering every set-aside award fraudulent.

**Detection signal in SAM.gov:** `ultimateParentEntityUEI` field shows whether the awardee has
a large-business ultimate parent. Cross-reference parent UEI against SAM.gov size classification.

---

## SBA Size Standards API

SBA provides a machine-readable API for all 997 NAICS codes:

```
https://api.sba.gov/naics/naics.json
```

No authentication required. Returns JSON array with fields:
- `naics_code`: 6-digit NAICS code
- `naics_description`: industry description
- `small_business_size_standard`: revenue ceiling (e.g., "$15.0 million") or employee count (e.g., "500")
- `exception`: notes on special exceptions

**Usage in detection:** For each set-aside contract, look up the NAICS code in this API to get
the applicable size standard, then compare against SAM.gov self-reported revenue or employee count.

---

## Key Size Standard Examples

These NAICS codes appear frequently in procurement fraud cases:

| NAICS | Industry | Size Standard |
|---|---|---|
| 541512 | Computer systems design | $34.0M revenue |
| 541611 | Management consulting | $24.5M revenue |
| 236220 | Commercial/industrial construction | $45.0M revenue |
| 561210 | Facilities support services | $47.0M revenue |
| 332710 | Machine shops | 500 employees |
| 336413 | Aircraft parts manufacturing | 1,500 employees |

*These are examples; always retrieve current values from SBA API — standards are periodically updated.*

---

## Size Standard Violations: What to Look For

**Signal 1 — SAM self-reported exceeds standard:**
SAM.gov entity records include optional self-reported `annualRevenue` and `numberOfEmployees`
fields. If these exceed the applicable NAICS size standard, the entity is self-declaring
itself ineligible — yet may continue receiving set-aside awards.

**Note:** The `annualRevenue` field is only available in the PUBLIC tier of the SAM.gov extract
for some entity types; it may be blank in the public extract even when the entity has reported
it in the full (non-public) system. This limits detection from public data alone.

**Signal 2 — Cumulative awards as revenue proxy:**
If a vendor's total USAspending awards over 5 fiscal years substantially exceed the NAICS size
standard, this is a proxy indicator that the vendor may be out-of-size. Not conclusive (contract
revenue ≠ total revenue), but sufficient to flag for investigation.

**Signal 3 — Employee count from LinkedIn/public records:**
For larger suspected frauds, employee count can be cross-referenced from public LinkedIn
profiles or corporate filings. Not automatable from bulk procurement data.

---

## Clause Text Retrieval

> **SBA size standards API:**
> `https://api.sba.gov/naics/naics.json`
> **SBA size standards final rule:**
> `https://www.federalregister.gov` (search "SBA size standards final rule")
> **13 CFR Part 121 (SBA small business size regulations):**
> `https://www.ecfr.gov/current/title-13/chapter-I/part-121`

## Related

- [[set-aside-programs]] — which programs use these size standards
- [[certification-obligations]] — when a firm must recertify after exceeding size standard
- [[hook-certification-fraud]] — full anomaly→legal chain
- [[sam-entity-field-map]] — SAM.gov API fields for size data
