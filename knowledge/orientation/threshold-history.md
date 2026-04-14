---
name: FAR Acquisition Threshold History
description: SAT and MPT values by FAC effective date; critical for applying the correct threshold when analyzing historical contract data.
type: orientation
domain: orientation
tags: [sat, mpt, simplified-acquisition-threshold, micro-purchase-threshold, far-2-101, order-splitting, threshold-history]
far_parts: [2, 13]
far_version: "FAC-2025-06"
created: 2026-04-14
last_verified: 2026-04-14
related:
  - "[[coverage-map]]"
  - "[[simplified-acquisition]]"
  - "[[hook-order-splitting]]"
  - "[[extent-competed-codes]]"
---

# FAR Acquisition Threshold History

The Simplified Acquisition Threshold (SAT) and Micro-Purchase Threshold (MPT) define the
boundaries below which reduced competition documentation is required. Fraud patterns that
exploit these thresholds (order splitting, micro-purchase aggregation) must be analyzed using
the threshold value **in effect at the contract award date**, not the current value.

**Legal authority for adjustment:** 41 U.S.C. § 1908 mandates inflation adjustment every five
years using the Consumer Price Index for All Urban Consumers (CPI-U).

---

## Simplified Acquisition Threshold (SAT) — FAR 2.101 / FAR Part 13

Contracts below the SAT qualify for Simplified Acquisition Procedures (SAP) under FAR Part 13,
which have reduced competition documentation and oversight requirements. Vendors and contracting
officers exploit this by splitting a single requirement into multiple awards each below the SAT.

| Effective Date | SAT Value | FAC | Federal Register |
|---|---|---|---|
| October 1, 2025 | **$350,000** | FAC-2025-06 | FR 2025-16412 (Aug 27, 2025) |
| October 1, 2015 | $250,000 | FAC-2005-83 | FR 2013-21057 |
| November 24, 2008 | $150,000 | FAC-2005-29 | FR 2008-23786 |
| (pre-2008) | $100,000 | — | National Defense Authorization Act FY1994 |

**For historical analysis:** A $300,000 contract awarded in FY2022 was **above** the then-applicable
SAT of $250,000 and should have been competed. The same contract awarded in FY2026 is **below**
the current $350,000 SAT and may legitimately use SAP. Apply the threshold that was in effect
on the contract award date.

---

## Micro-Purchase Threshold (MPT) — FAR 2.101 / FAR 13.2

Purchases below the MPT require minimal competition and can be made without soliciting competing
offers (FAR 13.202). Primary fraud pattern: splitting a single requirement into multiple micro-
purchases to avoid even the minimal SAP competition requirements.

| Effective Date | MPT Value | FAC | Notes |
|---|---|---|---|
| October 1, 2025 | **$15,000** | FAC-2025-06 | FR 2025-16412 |
| October 1, 2015 | $10,000 | FAC-2005-83 | — |
| (pre-2015) | $3,000 | — | National Defense Authorization Act FY1994 |

**Exception — DOD:** The MPT for DOD is $10,000 (statutory), not the FAR civilian-agency $15,000,
per 10 U.S.C. § 3204(a)(1). Verify agency type when applying this threshold.

---

## Other Significant Thresholds

These thresholds interact with fraud detection patterns:

| Threshold | Current Value | FAR Reference | Fraud Relevance |
|---|---|---|---|
| Contract reporting threshold (FPDS) | $10,000 | FAR 4.606 | Awards below this threshold may not appear in FPDS |
| Subaward reporting threshold (FFATA) | $30,000 | 2 CFR 170 | Subawards below this are invisible in USAspending |
| Prime contract subaward reporting trigger | $750,000 ($1.5M construction) | FAR 52.204-10 | Primes below this are not required to report subawards |
| Procurement Integrity Act 1-year bar trigger | $10,000,000 | 41 U.S.C. § 2104 | Post-employment bar for contracting officials |
| Certified cost or pricing data threshold | $2,000,000 | FAR 15.403-4 | Below this: no TINA requirement; pricing opacity |
| Other Than Full and Open Competition J&A approval | $750,000 (CO), $15M (Head of Contracting Activity) | FAR 6.304 | Approval authority determines detectability via oversight chain |

---

## Impact on Detection Rules

**Order splitting detection (hook-order-splitting):**
- FY2019–FY2025: flag awards clustered just below $250,000
- FY2026+: flag awards clustered just below $350,000
- Always check the award date, not the analysis date

**Sole-source extent_competed codes:**
- FPDS code G ("Not Competed under SAP") applies to awards below the SAT; a G-coded award
  above the SAT is a data anomaly requiring investigation
- Code F ("Competed under SAP") is the legitimate SAP code; cluster detection should focus
  on G, not F

**Micro-purchase aggregation:**
- For DOD contracts: use $10,000 (statutory floor), regardless of FAR civilian threshold
- Flag same vendor + same program office + N awards in 30-day window, each below MPT, summing above MPT

---

## Clause Text Retrieval

> **SAT definition:** 48 CFR 2.101
> `https://www.ecfr.gov/current/title-48/chapter-1/part-2/section-2.101`
> **FAC-2025-06 source:** Federal Register 2025-16412 (August 27, 2025)

## Related

- [[coverage-map]] — navigation dispatch
- [[simplified-acquisition]] — Part 13 procedures that the SAT governs
- [[hook-order-splitting]] — how threshold exploitation appears as a data pattern
- [[extent-competed-codes]] — F/G codes that tag SAP-range procurements
