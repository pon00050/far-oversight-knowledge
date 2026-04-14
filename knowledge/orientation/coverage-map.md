---
name: FAR Coverage Map
description: Which FAR Parts are relevant to procurement oversight and fraud detection, and how they map to observable fraud patterns in FPDS/USAspending/SAM.gov data.
type: orientation
domain: orientation
tags: [far-overview, coverage, fraud-detection, fpds, usaspending, sam-gov]
far_parts: [2, 3, 6, 13, 15, 19, 31, 43, 44, 49, 52]
far_version: "FAC-2025-06"
created: 2026-04-14
last_verified: 2026-04-14
related:
  - "[[threshold-history]]"
  - "[[supplement-overview]]"
  - "[[extent-competed-codes]]"
  - "[[hook-order-splitting]]"
  - "[[hook-sole-source-manipulation]]"
  - "[[hook-scope-creep]]"
  - "[[hook-certification-fraud]]"
  - "[[hook-passthrough]]"
  - "[[hook-kickback-indicators]]"
  - "[[fpds-field-map]]"
  - "[[cardinal-change-doctrine]]"
---

# FAR Coverage Map

This note is the navigation dispatch layer. Start here to find which Part of FAR governs the
anomaly you are investigating, then follow the link to the relevant hook note.

FAR has 53 Parts (some reserved). Of these, **11 Parts** are directly relevant to procurement
fraud detection from public data. The remaining Parts (labor law, environmental, IT acquisition,
forms, etc.) do not produce detectable fraud signals in FPDS/USAspending/SAM.gov data.

---

## Relevant FAR Parts for Oversight

| FAR Part | Title | Primary Fraud Risk | Observable Signal | Hook Note |
|---|---|---|---|---|
| **Part 2** | Definitions | Vocabulary for all signals | Threshold values (SAT, MPT) | [[threshold-history]] |
| **Part 3** | Improper Business Practices | Kickback relationships | Repeated sole-source, same CO + vendor | [[hook-kickback-indicators]] |
| **Part 6** | Competition Requirements | Sole-source without justification | `extent_competed` C or G code | [[hook-sole-source-manipulation]] |
| **Part 13** | Simplified Acquisition Procedures | Order splitting to avoid competition | Awards clustered below SAT threshold | [[hook-order-splitting]] |
| **Part 15** | Contracting by Negotiation | De facto sole-source filed as competitive | `extent_competed` A + `numberOfOffersReceived` = 1 | [[hook-sole-source-manipulation]] |
| **Part 19** | Small Business Programs | Certification fraud; pass-through | SAM cert expiration; subaward concentration | [[hook-certification-fraud]], [[hook-passthrough]] |
| **Part 31** | Cost Principles | Unallowable cost billing | Pricing above NAICS/PSC benchmark | (price benchmark — no hook note; external analysis required) |
| **Part 43** | Contract Modifications | Scope creep / amendment inflation | Modification value > 50% of original award | [[hook-scope-creep]] |
| **Part 44** | Subcontracting Policies | Pass-through; FAR 52.219-14 enforcement | Subaward concentration ratio | [[hook-passthrough]] |
| **Part 49** | Termination | T4C modifications as false-positive source | `reasonForModification` E or F codes | [[cardinal-change-doctrine]] |
| **Part 52** | Solicitation Provisions and Contract Clauses | Clause text for specific obligations | — (retrieve via eCFR API) | — |

---

## DFARS Coverage

For DOD contracts, the Defense FAR Supplement (DFARS, 48 CFR Chapter 2) adds requirements
alongside base FAR. Key DFARS provisions for oversight:

| DFARS Clause | Topic | Relationship to Base FAR |
|---|---|---|
| 252.219-7003 | Small business subcontracting plan (DOD) | Strengthens FAR 52.219-14 for DOD |
| 252.215-7010 | Requirements for certified cost or pricing data | Reinforces FAR Part 15 competitive pricing |
| 252.244-7001 | Contractor purchasing system administration | FAR Part 44 equivalent for DOD |

See [[supplement-overview]] for full agency supplement landscape.

---

## Parts Excluded from This Knowledge Base

These Parts exist in FAR but do not generate detectable signals in FPDS/USAspending/SAM.gov:

- **Parts 22–23**: Labor law and environmental — compliance is self-certified but not verifiable from award data
- **Parts 24–27**: Privacy, foreign acquisition, patents — no bulk data artifacts
- **Parts 28–30**: Bonds, taxes, cost accounting standards — requires contract-level document review
- **Parts 34–41**: Specialized acquisitions (R&D, construction, IT, utilities) — domain-specific; fraud patterns handled by relevant hook notes above
- **Parts 45–48**: Property, quality, transportation, value engineering — no bulk data signals
- **Parts 50–53**: Extraordinary actions, use of government sources, forms — administrative

---

## Reading Paths

**"An anomaly was detected. What FAR rule was violated?"**
Find the fraud pattern type in the table above → follow the hook note link.

**"I have a detection signal from FPDS. What FAR obligation does this field record?"**
→ [[fpds-field-map]] or [[usaspending-field-map]] → relevant domain note above

**"Does the right threshold apply to this contract year?"**
→ [[threshold-history]]

---

## Clause Text Retrieval

> **Retrieve any FAR clause:** `https://www.ecfr.gov/current/title-48/chapter-1/part-N`
> **Via ecfr-mcp:** `get_cfr_structure(title=48, chapter=1, part=N)`
> **Official source:** [github.com/GSA/GSA-Acquisition-FAR](https://github.com/GSA/GSA-Acquisition-FAR)

## Related

- [[threshold-history]] — SAT/MPT by FAC effective date
- [[supplement-overview]] — FAR vs DFARS vs agency supplements
- [[fpds-field-map]] — FPDS field → FAR obligation map
