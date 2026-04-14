---
name: FAR 52.219-14 Limitations on Subcontracting
description: Self-performance requirement for set-aside service contracts (50% rule); ostensible subcontractor rule (13 CFR 121.103(h)(4)); DFARS 252.219-7003 for DOD; subaward concentration ratio as detection proxy.
type: context
domain: small-business
tags: [far-52-219-14, limitations-on-subcontracting, 50-percent-rule, self-performance, ostensible-subcontractor, pass-through, dfars-252-219-7003, subaward]
far_parts: [19, 44, 52]
far_version: "FAC-2025-06"
created: 2026-04-14
last_verified: 2026-04-14
related:
  - "[[set-aside-programs]]"
  - "[[size-standards]]"
  - "[[certification-obligations]]"
  - "[[hook-passthrough]]"
  - "[[sam-entity-field-map]]"
  - "[[usaspending-field-map]]"
---

# FAR 52.219-14 Limitations on Subcontracting

FAR 52.219-14 is the clause that prevents small business set-aside contracts from being
passed through to large businesses. It requires that the small business prime contractor
actually perform a minimum percentage of the work using its own employees. Violating this
clause while certifying compliance is fraud under 31 U.S.C. § 3729(a)(1)(A).

---

## The Self-Performance Requirements

FAR 52.219-14 sets minimum self-performance thresholds by contract type:

| Contract Type | Minimum Self-Performance | What Is Measured |
|---|---|---|
| **Service contracts** | **50%** of the cost of contract performance (excluding materials) | Performed by prime's own employees |
| **Supply contracts** | **50%** of manufacturing cost | Prime must be the actual manufacturer, or add substantial value |
| **Construction** | **15%** of the cost of performance | Prime's own workforce |
| **General construction** | 85% may be subcontracted | Only 15% required by prime's own employees |
| **Specialty trade construction** | 25% self-performance minimum | Prime's own employees |

**The operative test for service contracts:** Does the prime contractor perform at least 50%
of the cost of contract performance with its **own employees**, excluding materials costs?
"Own employees" = employees on the prime's payroll, not the subcontractor's.

---

## DFARS 252.219-7003 (DOD Variation)

For DOD small business set-aside contracts, DFARS 252.219-7003 implements stricter requirements
that supplement base FAR 52.219-14. Key differences:

- DFARS version applies specifically to Small Business Concerns under DOD contracts
- Additional reporting requirements for subcontracting under DOD
- Verification requirements that are more explicit than base FAR

For DOD contracts, check DFARS 252.219-7003 alongside base FAR 52.219-14.

> **DFARS 252.219-7003:**
> `https://www.ecfr.gov/current/title-48/chapter-2/subchapter-H/part-252/subpart-252.2/section-252.219-7003`

---

## The Ostensible Subcontractor Rule

**13 CFR 121.103(h)(4)** (SBA affiliation rules): If a subcontractor is performing the
primary and vital requirements of a set-aside contract, OR if the prime is unusually reliant
on the subcontractor, the prime and subcontractor are treated as **affiliated** for size
standard purposes.

The consequence: if the subcontractor is large, the affiliation makes the prime "other than
small" — rendering the prime ineligible for the set-aside at the time of award.

**Two distinct liability theories from the same pass-through fact pattern:**
1. **FAR 52.219-14 violation** (operational): the prime failed to perform 50% with own employees
2. **Ostensible subcontractor rule** (eligibility): the prime was ineligible at award because
   its relationship with the sub rendered it non-small

Both can apply simultaneously. The ostensible subcontractor theory is often harder to detect
from public data because it requires evidence of the reliance relationship, not just subaward amounts.

---

## Subaward Concentration as Detection Proxy

USAspending subaward data provides first-tier subcontract awards reported by the prime under
FFATA requirements. Detection logic:

**Step 1:** Identify set-aside prime contracts (non-blank `set_aside_type` in FPDS)
**Step 2:** For each prime, retrieve subaward records (requires USAspending subawards API)
**Step 3:** Sum subaward amounts by subawardee UEI
**Step 4:** Calculate concentration ratio: top subawardee amount / prime contract total value
**Step 5:** Flag if concentration ratio > 0.50 AND top subawardee is classified large in SAM.gov

**Limitations:**
- Subaward reporting threshold: prime contract ≥ $750,000 (≥ $1.5M for construction)
- Subaward reporting: subawards ≥ $30,000 must be reported
- Reporting accuracy: fraudulent primes may underreport or omit subawards
- Only first-tier: sub-subcontracting (sub's subs) is invisible in public data

---

## Clause Text Retrieval

> **FAR 52.219-14 (Limitations on Subcontracting):**
> `https://www.ecfr.gov/current/title-48/chapter-1/part-52/subpart-52.2/section-52.219-14`
> Via ecfr-mcp: `lookup_far_clause(part=52, section="52.219-14")`
> **13 CFR 121.103(h)(4) (Ostensible subcontractor rule):**
> `https://www.ecfr.gov/current/title-13/chapter-I/part-121/subpart-A/section-121.103`

## Related

- [[set-aside-programs]] — which programs trigger FAR 52.219-14 inclusion
- [[hook-passthrough]] — full anomaly→legal chain for pass-through fraud
- [[usaspending-field-map]] — subaward data fields
- [[sam-entity-field-map]] — how to check subawardee size classification
