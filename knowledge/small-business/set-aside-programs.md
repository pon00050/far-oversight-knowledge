---
name: Small Business Set-Aside Programs
description: 8(a)/HUBZone/SDVOSB/WOSB program rules; eligibility criteria; FPDS set-aside type codes; VA-CVE vs SBA SDVOSB verification distinction.
type: context
domain: small-business
tags: [far-part-19, set-aside, 8a, hubzone, sdvosb, wosb, edwosb, sba, fpds-set-aside-code, va-cve]
far_parts: [19]
far_version: "FAC-2025-06"
created: 2026-04-14
last_verified: 2026-04-14
related:
  - "[[size-standards]]"
  - "[[certification-obligations]]"
  - "[[subcontracting-limits]]"
  - "[[hook-certification-fraud]]"
  - "[[supplement-overview]]"
---

# Small Business Set-Aside Programs

Federal law (15 U.S.C. §§ 631 et seq.) and FAR Part 19 require agencies to reserve a portion
of contract opportunities for businesses with specific certifications. The government-wide
small business prime contracting goal is 23% of eligible prime contract dollars annually (FAR
19.201). Fraud occurs when businesses falsely claim eligibility for these programs to access
set-aside contracts.

---

## Program Eligibility Matrix

| Program | FAR Subpart | Core Eligibility | Size Standard | Who Verifies |
|---|---|---|---|---|
| **8(a) Business Development** | 19.8 | Socially and economically disadvantaged individual owns ≥51% and controls operations | NAICS-specific (SBA) | SBA (SBA Certify) |
| **HUBZone** | 19.13 | Principal office in Historically Underutilized Business Zone; ≥35% employees reside in HUBZone | NAICS-specific (SBA) | SBA (SBA Certify) |
| **SDVOSB** | 19.14 | ≥51% owned and controlled by service-disabled veteran | NAICS-specific (SBA) | SBA (default) OR VA-CVE (for VA contracts) |
| **WOSB** | 19.15 | ≥51% owned and controlled by woman; in underrepresented industry per SBA | NAICS-specific (SBA) | SBA (SBA Certify) |
| **EDWOSB** | 19.15 | WOSB + economically disadvantaged woman | NAICS-specific (SBA) | SBA (SBA Certify) |
| **Small Business (general)** | 19.5 | Meets applicable NAICS size standard | NAICS-specific (SBA) | Self-certified in SAM.gov |

---

## FPDS Set-Aside Type Codes

The `typeOfSetAside` field (also `set_aside_type` in USAspending) records which program
the contract was reserved for:

| Code | Program |
|---|---|
| SBA | Small Business Act — general set-aside |
| 8A | 8(a) competitive |
| 8AN | 8(a) sole source |
| HZC | HUBZone competitive |
| HZS | HUBZone sole source |
| VSB | Very Small Business |
| SBP | Small Business set-aside (partial) |
| SDVOSBC | SDVOSB competitive |
| SDVOSBS | SDVOSB sole source |
| WOSB | WOSB competitive |
| EDWOSB | Economically Disadvantaged WOSB competitive |
| (blank) | No set-aside — full and open competition |

**Detection use:** Join FPDS `set_aside_type` against SAM.gov `sbaBusinessTypeList` to verify
the awardee held the claimed certification at time of award. A mismatch is a fraud signal.

---

## VA-CVE vs. SBA SDVOSB Programs

**Critical distinction:** VA maintains its own SDVOSB verification program through the Center
for Verification and Evaluation (CVE), separate from SBA's verification.

- **SBA-verified SDVOSB:** Valid for SDVOSB set-asides at all agencies except VA
- **VA-CVE-verified SDVOSB:** Required for SDVOSB set-asides at VA

A vendor with SBA SDVOSB verification but NO VA-CVE verification is ineligible for VA SDVOSB
set-aside contracts. This is a common fraud vector: vendors use SBA SAM.gov certification
to bid on VA set-aside contracts they are ineligible for.

**Data limitation:** SAM.gov does not expose VA-CVE verification status in the public extract.
VA-CVE status requires querying VA's CVE database directly or using the VA vendor information
pages.

---

## 8(a) Program — Special Fraud Exposure

The 8(a) program allows sole-source awards (no competition required) up to $4.5M ($7.5M for
manufacturing) — the highest sole-source threshold outside national security. This creates
the most lucrative fraud opportunity: false 8(a) certification enables large sole-source awards
with minimal oversight.

**2025 SBA full-scale audit context:** SBA Office of General Counsel announced a retrospective
15-year audit of the 8(a) program in 2025, targeting high-dollar limited-competition contracts
and joint ventures. Enforcement is heightened.

**Detection focus:** 8(a) sole-source awards (FPDS code 8AN) where SAM.gov certification
shows: (1) expired certification date, (2) revenue/employees approaching or exceeding size
standard, or (3) `ultimateParentEntityUEI` pointing to a large business parent.

---

## Size Standard Interaction

Every set-aside program requires the awardee to meet the applicable SBA size standard for the
NAICS code of the contract. A small business that grows above its size standard must recertify
and is ineligible for new set-aside awards in that NAICS code. See [[size-standards]] for
threshold details and [[certification-obligations]] for recertification timing.

---

## Clause Text Retrieval

> **FAR Part 19 (Small Business Programs):**
> `https://www.ecfr.gov/current/title-48/chapter-1/part-19`
> **15 U.S.C. § 644 (SBA contracting requirements):**
> Via Cornell LII: `https://www.law.cornell.edu/uscode/text/15/644`

## Related

- [[size-standards]] — SBA NAICS thresholds and affiliate aggregation rules
- [[certification-obligations]] — recertification timing, SAM.gov expiration fields
- [[subcontracting-limits]] — FAR 52.219-14 self-performance rules
- [[hook-certification-fraud]] — full anomaly→legal chain
- [[supplement-overview]] — VA-CVE vs. SBA distinction
