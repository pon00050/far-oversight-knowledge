---
name: FAR Supplement Overview
description: Relationship between base FAR and agency-specific FAR supplements (DFARS, VAAR, GSAM, NASA FAR Supplement); which supplements materially affect fraud detection analysis.
type: orientation
domain: orientation
tags: [dfars, vaar, gsam, nasa-far-supplement, far-supplements, agency-supplements, dod]
far_parts: []
far_version: "FAC-2025-06"
created: 2026-04-14
last_verified: 2026-04-14
related:
  - "[[coverage-map]]"
  - "[[subcontracting-limits]]"
  - "[[set-aside-programs]]"
---

# FAR Supplement Overview

The base FAR (48 CFR Chapter 1, Parts 1–53) governs all federal executive agency acquisitions.
Each major agency also publishes its own FAR Supplement implementing additional requirements.
Supplements are codified in 48 CFR Chapters 2–99.

For fraud detection, the supplement tier matters when: (1) the violation involves a supplement-
specific clause rather than base FAR, or (2) the supplement changes a threshold or eligibility
rule that affects the detection logic.

---

## Supplement Hierarchy

```
48 CFR Chapter 1       — Federal Acquisition Regulation (FAR) — ALL agencies
    ↓ agencies add:
48 CFR Chapter 2       — Defense FAR Supplement (DFARS) — DOD
48 CFR Chapter 3       — Health and Human Services Acquisition Regulation (HHSAR)
48 CFR Chapter 5       — GSA Acquisition Manual (GSAM) — GSA
48 CFR Chapter 18      — NASA FAR Supplement (NFS) — NASA
48 CFR Chapter 8       — Department of Veterans Affairs Acquisition Regulation (VAAR) — VA
48 CFR Chapter 4       — Department of Agriculture Acquisition Regulation
... (27+ agency supplements total)
```

When a supplement clause exists alongside a base FAR clause, the supplement clause takes
precedence for contracts let by that agency.

---

## DFARS — Defense FAR Supplement (DOD)

**Codified at:** 48 CFR Chapter 2, Parts 200–299
**Applies to:** All DOD (Army, Navy, Air Force, USMC, DARPA, DLA, MDA, etc.) contracts
**Official source:** [github.com/GSA/GSA-Acquisition-DFARS](https://github.com/GSA/GSA-Acquisition-DFARS)

DOD is the largest federal contracting agency by spend. Fraud patterns in DOD contracts
frequently involve DFARS clauses rather than base FAR.

**DFARS provisions relevant to oversight:**

| DFARS Clause | Topic | Relationship to Base FAR | Fraud Relevance |
|---|---|---|---|
| 252.219-7003 | Small business subcontracting plan (DOD) | Stronger than FAR 52.219-14 for DOD set-asides | Pass-through detection: DOD primes have additional self-performance requirements |
| 252.215-7010 | Requirements for certified cost or pricing data | Extends FAR 15.403-4 TINA threshold | Cost overstatement detection |
| 252.244-7001 | Contractor purchasing system administration | DOD-specific FAR Part 44 implementation | Subcontractor management oversight |
| 252.219-7000 | Restrictions on subcontracting (DOD) | Modifies FAR 52.219-14 for certain DOD set-asides | Pass-through threshold variations by contract type |

**DFARS retrieval:**
> `https://www.ecfr.gov/current/title-48/chapter-2`
> Via ecfr-mcp: `get_cfr_structure(title=48, chapter=2)`

---

## VAAR — Department of Veterans Affairs Acquisition Regulation

**Codified at:** 48 CFR Chapter 8
**Applies to:** All VA contracts

**SDVOSB fraud relevance:** VA operates its own SDVOSB verification program (Center for
Verification and Evaluation, CVE) distinct from SBA's program. An SDVOSB verified by SBA
may not be verified by VA-CVE. VA set-aside fraud detection requires checking VA-CVE
verification status, not just SAM.gov certification fields.

**Key difference from base FAR:** VA's SDVOSB program has stricter verification requirements
than FAR Part 19. A vendor eligible for SDVOSB set-asides under base FAR may be ineligible
for VA SDVOSB awards.

---

## GSAM — GSA Acquisition Manual

**Codified at:** 48 CFR Chapter 5
**Applies to:** GSA contracts, GSA Schedules (Federal Supply Schedules / MAS)
**Official source:** [github.com/GSA/GSA-Acquisition-GSAM](https://github.com/GSA/GSA-Acquisition-GSAM)

GSA Schedule contracts (Part 38 / MAS) are competed once at the Schedule level; individual
task orders are placed against the Schedule. This creates a different competition structure
where single-award task orders are not sole-source in the FAR 6.302 sense, but may still
indicate pricing anomalies.

---

## NASA FAR Supplement (NFS)

**Codified at:** 48 CFR Chapter 18
**Applies to:** NASA contracts

NASA contracts often involve significant R&D and cost-reimbursement elements. Amendment
inflation patterns may have different baseline expectations than fixed-price contracts.

---

## Implications for Fraud Detection

1. **Identify agency before applying detection thresholds.** A $200,000 sole-source award
   at DOD may be subject to different documentation requirements than at a civilian agency.

2. **SDVOSB fraud at VA uses a different eligibility database** (VA-CVE, not SAM.gov SBA
   fields). SAM.gov SDVOSB certification ≠ VA SDVOSB eligibility.

3. **GSA Schedule task orders are not FPDS extent_competed C/G** even if single-vendor.
   The competition happened at the Schedule level. Flag pricing outliers, not competition codes.

4. **DFARS subcontracting requirements for DOD small business set-asides** may be stricter
   than base FAR 52.219-14. Check DFARS 252.219-7003 for the applicable self-performance
   percentage for a DOD contract.

---

## eCFR Chapter Structure

| Chapter | Agency | 48 CFR Range |
|---|---|---|
| 1 | FAR (all agencies) | Parts 1–99 |
| 2 | DOD (DFARS) | Parts 200–299 |
| 3 | HHS | Parts 300–399 |
| 4 | Agriculture | Parts 400–499 |
| 5 | GSA (GSAM) | Parts 500–599 |
| 8 | VA (VAAR) | Parts 800–899 |
| 18 | NASA (NFS) | Parts 1800–1899 |

> **Retrieve any supplement:** `https://www.ecfr.gov/current/title-48/chapter-N`

## Related

- [[coverage-map]] — navigation dispatch
- [[subcontracting-limits]] — FAR 52.219-14 and DFARS 252.219-7003 side by side
- [[set-aside-programs]] — VA-CVE vs SBA SDVOSB programs
