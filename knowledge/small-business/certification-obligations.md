---
name: Small Business Certification and Recertification Obligations
description: Recertification triggers after size standard changes; SAM.gov registration expiration; certification expiration vs. award date mismatch; SAM.gov API fields for expiration detection.
type: context
domain: small-business
tags: [certification, recertification, sam-gov, sba-certify, size-standard, expiration-date, small-business-fraud, far-19-301]
far_parts: [19]
far_version: "FAC-2025-06"
created: 2026-04-14
last_verified: 2026-04-14
related:
  - "[[set-aside-programs]]"
  - "[[size-standards]]"
  - "[[hook-certification-fraud]]"
  - "[[sam-entity-field-map]]"
---

# Small Business Certification and Recertification Obligations

A small business that initially qualifies for a set-aside program does not retain eligibility
permanently. Two distinct obligations keep eligibility current: SAM.gov active registration
(required for any federal contract) and SBA program certification (required for specific set-aside
programs). Continuing to receive set-aside awards after either expires or after size standards
are exceeded is fraud.

---

## SAM.gov Registration — Active Registration Requirement

FAR 4.1102 requires all federal contractors to be actively registered in SAM.gov. SAM.gov
registrations expire annually (12-month validity from date of registration or renewal).

**Data artifact:** SAM.gov entity API field `registrationExpirationDate` (or equivalent in the
SAM extract) shows when the registration expires. A contract awarded after the registration
expiration date is awarded to an entity that was not in active SAM.gov status — a technical
violation that may also indicate the vendor ceased operations or is inactive.

**Fraud significance:** Low on its own (often administrative failure). High when combined with
continued award receipt after expiration and active subcontracting to the large affiliated entity.

---

## SBA Program Certification Expiration

SBA-specific certifications (8(a), HUBZone, WOSB, SDVOSB) have their own validity periods:

| Program | Certification Validity | SAM.gov Field |
|---|---|---|
| **8(a)** | 9 years total (4+5 split); annual review required | `sbaBusinessTypeList[].expirationDate` where `type` = "A6" |
| **HUBZone** | Annual recertification required | `sbaBusinessTypeList[].expirationDate` where `type` = "QF" |
| **WOSB/EDWOSB** | Annual recertification required (as of 2023 certification rule) | `sbaBusinessTypeList[].expirationDate` where `type` = "A2"/"QE" |
| **SDVOSB** | Annual recertification required (as of 2023 SBA rule) | `sbaBusinessTypeList[].expirationDate` where `type` = "QA" |

**SBA type codes in SAM.gov:**
- A6 = 8(a) certified
- QF = HUBZone certified
- A2 = Women-Owned Small Business
- QE = Economically Disadvantaged WOSB
- QA = Service-Disabled Veteran-Owned Small Business

---

## Recertification After Size Standard Change

Independent of annual certification renewal, a company that **exceeds its applicable size
standard** mid-program has a continuous obligation to recertify when it no longer qualifies.

**Key situations requiring recertification (FAR 19.301-2):**
1. Long-term contracts (> 5 years): agency must request recertification at each option period
2. Mergers and acquisitions: triggering event requires immediate recertification
3. SBA can require recertification at any time
4. Contractor may self-report ineligibility (obligation, not just option)

**What fraud looks like:** A vendor grows substantially through contract awards (USAspending
cumulative awards approaching revenue size standard), does NOT voluntarily recertify, continues
accepting set-aside contracts at each option period without agency-initiated recertification,
and does not disclose affiliation with a large partner that has grown.

---

## Detection Signals from SAM.gov API

For each set-aside award, the following checks can be automated against SAM.gov API data:

**Check 1 — Certification expiration vs. award date:**
`sbaBusinessTypeList[x].expirationDate` < contract `award_date` → certification was expired
at time of award. This is a direct fraud signal if the vendor continues receiving set-aside
contracts after expiration.

**Check 2 — Ultimate parent is large:**
`ultimateParentEntityUEI` points to an entity with `businessTypeList` not including small
business self-certification → potential ostensible subcontractor or affiliate fraud.
See [[subcontracting-limits]] for the ostensible subcontractor rule.

**Check 3 — Multi-year award growth trajectory:**
Sum USAspending awards to the UEI across 5 fiscal years. Compare to NAICS size standard from
SBA API. If 5-year award total approaches or exceeds the revenue size standard, flag for
investigation. (Proxy only — total revenue ≠ USAspending awards, which may be a subset.)

**Limitation:** The SAM.gov PUBLIC extract does not include `annualRevenue` for all entity
types. Revenue-based size standard checks are thus limited to self-reported fields or
external data sources.

---

## Clause Text Retrieval

> **FAR 19.301-2 (Recertification of small business size and status):**
> `https://www.ecfr.gov/current/title-48/chapter-1/part-19/subpart-19.3/section-19.301-2`
> **SAM.gov Entity Management API documentation:**
> `https://open.gsa.gov/api/entity-api/`

## Related

- [[set-aside-programs]] — which programs require which certifications
- [[size-standards]] — SBA NAICS-specific thresholds
- [[hook-certification-fraud]] — full anomaly→legal chain
- [[sam-entity-field-map]] — SAM.gov API field names and types
