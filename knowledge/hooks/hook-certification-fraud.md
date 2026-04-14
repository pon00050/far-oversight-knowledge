---
name: Detection Hook — Small Business Certification Fraud
description: Complete anomaly-to-legal chain for false set-aside certification; FAR 52.219-14 recertification obligation; SAM.gov expiration vs. award date; size standard exceedance; FCA per-award false claim.
type: hook
domain: small-business
tags: [certification-fraud, set-aside, 8a, hubzone, sdvosb, wosb, sba-size-standard, sam-expiration, far-19, false-claims-act, fca-3729-a-1-a, sba-2025-audit]
far_parts: [19, 52]
far_version: "FAC-2025-06"
created: 2026-04-14
last_verified: 2026-04-14
related:
  - "[[fca-doctrine]]"
  - "[[set-aside-programs]]"
  - "[[size-standards]]"
  - "[[certification-obligations]]"
  - "[[subcontracting-limits]]"
  - "[[hook-passthrough]]"
  - "[[sam-entity-field-map]]"
---

# Detection Hook — Small Business Certification Fraud

---

## Violation Definition

Small business set-aside certifications require the awardee to be eligible **at the time of
each award**. Two distinct violation paths:

**Path A — Expired/lapsed certification:**
The vendor's SBA program certification (8(a), HUBZone, SDVOSB, WOSB) expired before the
contract award date. The vendor accepted the award while knowing the certification was no longer
valid. Each award after expiration is a false certification under FAR Part 19.

**Path B — Size standard exceedance:**
The vendor grew above its applicable SBA NAICS size standard (revenue or employee count exceeds
the threshold) but continued accepting set-aside awards without recertifying as "other than small."
SBA's recertification rules (FAR 19.301-2) require the vendor to self-report ineligibility.

**Path C — Front company / false ownership:**
The vendor falsely certified ownership and control by a qualifying individual (e.g., a socially
disadvantaged owner, a service-disabled veteran) while actual operational control rested with
a non-qualifying person or a large business. Each set-aside contract obtained under this
arrangement is a fraud.

---

## Observable Data Signal

**Signal 1 — Certification expiration vs. award date:**
| Check | Source | Fraud Indicator |
|---|---|---|
| `sbaBusinessTypeList[x].expirationDate` | SAM.gov Entity API | < contract `action_date` in FPDS |
| `set_aside_type` | FPDS / USAspending | Non-blank → set-aside program used |

Join FPDS `awardee_uei` against SAM.gov entity record. If expiration date < award date, flag.

**Signal 2 — SAM self-reported size vs. NAICS standard:**
| Check | Source | Fraud Indicator |
|---|---|---|
| `numberOfEmployees` | SAM.gov entity (if populated) | > employee size standard for NAICS |
| `annualRevenue` | SAM.gov entity (PUBLIC extract limitation — may be blank) | > revenue size standard for NAICS |
| NAICS size standard | SBA API (`api.sba.gov/naics/naics.json`) | Benchmark for comparison |

**Signal 3 — Ultimate parent is large:**
| Check | Source | Fraud Indicator |
|---|---|---|
| `ultimateParentEntityUEI` | SAM.gov entity | Non-null → has a corporate parent |
| Parent's `businessTypeList` | SAM.gov entity (parent UEI lookup) | Does not include "small business" self-cert |

**Signal 4 — Award trajectory proxy:**
Cumulative USAspending awards to the vendor over 5 fiscal years, compared to the NAICS revenue
size standard. If cumulative awards approach or exceed the size standard, flag for investigation.
(Proxy only — total revenue includes non-federal revenue; USAspending awards may understate.)

---

## Detection Rule

**Primary rule (certification expiration):**
```
For each set-aside contract:
  vendor_cert_expiration  = SAM.gov sbaBusinessTypeList[x].expirationDate
                            (where x matches the set_aside_type program)
  award_date              = FPDS action_date

Flag if vendor_cert_expiration < award_date
  AND set_aside_type is not null
```

**Secondary rule (size trajectory):**
```
cumulative_awards_5yr = sum(federal_action_obligation) for vendor UEI, rolling 5 FY
naics_revenue_standard = SBA API lookup for contract NAICS code

Flag if cumulative_awards_5yr > 0.75 × naics_revenue_standard
  AND vendor continues receiving set-aside awards in the same NAICS code
```

**Tertiary rule (parent affiliation):**
```
Flag if ultimateParentEntityUEI ≠ null
  AND ultimateParentEntityUEI ≠ vendor UEI (is actually a different entity)
  AND parent entity businessTypeList does not include small business classification
  AND vendor is receiving set-aside contracts
```

---

## FCA Liability Chain

1. Vendor accepts a set-aside contract with an expired certification OR knowing it exceeds
   the size standard OR having made false certifications about ownership and control
2. Certification of eligibility is made at award (either explicitly in the proposal or
   implicitly by registering as a set-aside eligible entity in SAM.gov)
3. That certification is false at the time it is made
4. Vendor submits invoices for work performed on the set-aside contract
5. Each invoice is a false claim — it was paid under a contract the vendor was ineligible to hold
6. **31 U.S.C. § 3729(a)(1)(A):** "Any person who knowingly presents, or causes to be
   presented, a false or fraudulent claim for payment or approval" is liable for 3× the
   contract value + civil penalties
7. Continuing obligation: each option exercise on a long-term set-aside contract requires
   recertification — each false recertification generates a new FCA exposure

**Statutory hook (15 U.S.C. § 645(d)):** SBA's own statute makes it a crime to misrepresent
a firm's status as a small business concern in any bid or proposal. This creates criminal exposure
parallel to the FCA civil exposure.

---

## Enforcement Pattern

Set-aside fraud is one of the most commonly prosecuted federal procurement fraud categories.
Enforcement patterns:

- **Front company schemes** (false ownership/control) are most frequently triggered by
  whistleblowers — former employees or business partners who know the qualifying owner is
  nominal, not operational
- **Size standard violations** are most frequently identified through SBA audits, which compare
  tax returns (showing actual revenue) against size certifications
- **Certification expiration** cases often involve entities that allowed certifications to lapse
  during a period of management transition, then continued bidding without noticing the gap
- **2025 SBA 8(a) audit:** SBA announced a full 15-year retrospective audit of the 8(a) program
  in 2025, raising the enforcement environment significantly for 8(a) participants

Dollar recoveries in set-aside fraud cases have ranged from low millions (single-contract cases)
to several hundred million for large multi-year programs covering many agencies.

---

## Limitations

**What public data cannot show:**
- Actual revenue or employee count (SAM.gov public extract has limited financial data;
  `annualRevenue` may be blank)
- Ownership and control structure (beneficial ownership is not in SAM.gov)
- Whether the vendor knowingly continued after becoming ineligible vs. negligently failed to recertify

**Data coverage limitations:**
- SAM.gov 6-month recency window: bulk extracts typically available from the last 6 months;
  historical certification status at a specific past award date requires accumulated extract archive
- VA SDVOSB: SAM.gov certification ≠ VA-CVE verification; VA contracts require separate check
  (see [[supplement-overview]])

**Whistleblower dependency:** Moderate for expiration/size cases (analytics can establish the
pattern); high for ownership/control cases (control structure requires insider knowledge).

---

## Clause Text Retrieval

> **FAR Part 19 (Small Business Programs):**
> `https://www.ecfr.gov/current/title-48/chapter-1/part-19`
> **FAR 19.301-2 (Recertification requirements):**
> `https://www.ecfr.gov/current/title-48/chapter-1/part-19/subpart-19.3/section-19.301-2`
> **15 U.S.C. § 645(d) (Criminal penalty for misrepresentation):**
> `https://www.law.cornell.edu/uscode/text/15/645`

## Related

- [[certification-obligations]] — recertification timing and SAM.gov fields
- [[size-standards]] — SBA NAICS thresholds and affiliate aggregation
- [[hook-passthrough]] — pass-through fraud often co-occurs with certification fraud
- [[sam-entity-field-map]] — complete SAM.gov API field reference
