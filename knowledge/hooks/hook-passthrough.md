---
name: Detection Hook — Subcontracting Pass-Through Fraud
description: Complete anomaly-to-legal chain for pass-through fraud; FAR 52.219-14 50% self-performance rule; ostensible subcontractor rule (13 CFR 121.103(h)(4)); subaward concentration ratio; DFARS 252.219-7003; FCA per-contract liability.
type: hook
domain: small-business
tags: [pass-through, passthrough, far-52-219-14, subcontracting, ostensible-subcontractor, subaward-concentration, set-aside, false-claims-act, fca-3729-a-1-a, dfars-252-219-7003, ffata]
far_parts: [19, 44, 52]
far_version: "FAC-2025-06"
created: 2026-04-14
last_verified: 2026-04-14
related:
  - "[[fca-doctrine]]"
  - "[[subcontracting-limits]]"
  - "[[set-aside-programs]]"
  - "[[certification-obligations]]"
  - "[[hook-certification-fraud]]"
  - "[[usaspending-field-map]]"
  - "[[sam-entity-field-map]]"
---

# Detection Hook — Subcontracting Pass-Through Fraud

---

## Violation Definition

A certified small business wins a set-aside prime contract, then subcontracts substantially
all the work to a large business. The small business performs no meaningful work — it is a
"pass-through" or sham prime that exists only to capture set-aside eligibility that the large
business lacks. The large business receives the economic benefit; the small business collects
a fee or markup for lending its certification.

**The violated rule:** FAR 52.219-14 (Limitations on Subcontracting) requires that on
set-aside service contracts, the prime must perform at least **50% of the cost of contract
performance** (excluding materials) with its **own employees**. A pass-through prime performs
essentially 0% with its own employees.

**Two separate legal theories from the same fact pattern:**

1. **FAR 52.219-14 violation (operational):** The prime failed to perform 50% with own employees
2. **Ostensible subcontractor rule (13 CFR 121.103(h)(4)) (eligibility):** The prime's unusual
   reliance on the subcontractor means the two firms are "affiliated" — the prime is not actually
   small when the large sub's size is aggregated — making the prime ineligible at time of award

Both theories can apply simultaneously, each generating independent FCA exposure.

---

## Observable Data Signal

**Primary detection source:** USAspending subaward data (FFATA-mandated reporting)

**Subaward reporting requirements:**
- Prime contracts ≥ $750,000 (≥ $1.5M for construction) must report subawards
- Subawards ≥ $30,000 must be reported
- Reporting is first-tier only (sub-subcontracts not included)

**Key fields in USAspending subaward data:**
| Field | Purpose |
|---|---|
| `prime_award_unique_key` | Links subaward to prime contract |
| `subawardee_uei` | Identifies the subcontractor |
| `subaward_amount` | Dollar value of subaward |
| `subawardee_name` | Subcontractor name |

**Concentration ratio calculation:**
```
For each prime contract:
  top_sub_amount = max subaward amount to any single subawardee UEI
  prime_value    = federal_action_obligation of prime contract

concentration_ratio = top_sub_amount / prime_value
```

**Primary flag:**
```
Flag if:
  concentration_ratio > 0.50
  AND prime set_aside_type is not null (set-aside contract)
  AND subawardee is classified "other than small" in SAM.gov
     (businessTypeList does not include small business self-certification)
```

---

## Detection Rule

**Full rule with data joins:**
```
Step 1: Identify set-aside prime contracts
  WHERE set_aside_type IS NOT NULL
  AND federal_action_obligation > $1,000,000  (signal floor)

Step 2: Retrieve subaward records for each prime
  JOIN usaspending_subawards ON prime_award_unique_key

Step 3: Calculate concentration ratio per prime
  concentration_ratio = max(subaward_amount) / prime_obligation
  top_subawardee_uei  = subawardee with max(subaward_amount)

Step 4: Check top subawardee size classification
  JOIN sam_entity ON top_subawardee_uei
  large_sub = (businessTypeList NOT CONTAINS "small business self-certification")

Step 5: Flag
  WHERE concentration_ratio > 0.50
  AND large_sub = TRUE
```

**Strengthen signal:**
- Top subawardee's ultimate parent is the same large business that bid and lost on the
  competed set-aside (i.e., the large business created the small business specifically for
  set-aside access)
- Prime contractor has few or no employees of its own (SAM.gov `numberOfEmployees` ≤ 5)
- Prime's cumulative self-reported employee count is implausibly small relative to contract size

---

## FCA Liability Chain

**Theory 1 — FAR 52.219-14 false certification:**
1. Prime accepts set-aside contract; contract includes FAR 52.219-14 as a required clause
2. Prime certifies (at award and on invoices) that it will/does comply with the 50% rule
3. Prime subcontracts >50% of the work to a large business
4. Invoices submitted by the prime include this false certification
5. Each invoice is a false claim under **31 U.S.C. § 3729(a)(1)(A)**

**Theory 2 — Ostensible subcontractor / size eligibility:**
1. Prime is unusually reliant on the large sub: the sub provides all management, key personnel,
   and performs all substantive work
2. SBA ostensible subcontractor rule (13 CFR 121.103(h)(4)) treats prime and sub as affiliated
3. With affiliation, the prime exceeds its NAICS size standard — it was "other than small" at award
4. Each set-aside award obtained under this arrangement was a false certification of eligibility
5. Each invoice under each such award is a false claim under **31 U.S.C. § 3729(a)(1)(A)**

**Relator economics:** In a $10M set-aside contract, FCA treble damages are $30M. A whistleblower
(e.g., the large sub's employee who knew about the pass-through arrangement) could receive
15–25% of recovery with government intervention = $4.5M–$7.5M. This is a significant relator
incentive structure.

---

## Enforcement Pattern

Pass-through fraud is among the most litigated federal procurement fraud patterns. Characteristics:

- The largest-ever FCA settlement for small business set-aside fraud (as of 2022) was $48.5M
  in a case where a large food-service company used three nominally independent certified
  primes as vehicles to capture set-aside contracts, dictating pricing and performing
  substantially all the work
- Whistleblowers are typically employees of the large "sub" who understand the true structure
- Internal communications (email, contracts between prime and sub showing the large entity
  controlled the work) are the critical evidence
- The subaward concentration ratio in public data can range from 0.60 to 0.95+ in confirmed fraud cases

---

## Limitations

**Reporting threshold gaps:**
- Prime contracts < $750K are not required to report subawards — a significant portion of
  set-aside contracts is below this threshold
- Fraudulent primes may intentionally underreport subawards or report them at manipulated values
- Sub-subcontracting is completely invisible: if the large business subcontracts to itself
  through a second-tier entity, public data shows nothing

**Classification accuracy:**
- SAM.gov size classification reflects self-reported data; a large business that registers as
  "small" in SAM.gov will appear small in the detection check
- Cross-reference against SBA size standards API for NAICS-specific analysis

**Whistleblower dependency:** High — the subaward concentration ratio is a strong screen but
the actual self-performance failure requires operational-level evidence.

---

## Clause Text Retrieval

> **FAR 52.219-14 (Limitations on Subcontracting):**
> `https://www.ecfr.gov/current/title-48/chapter-1/part-52/subpart-52.2/section-52.219-14`
> **DFARS 252.219-7003 (DOD small business subcontracting):**
> `https://www.ecfr.gov/current/title-48/chapter-2/subchapter-H/part-252/subpart-252.2/section-252.219-7003`
> **13 CFR 121.103(h)(4) (Ostensible subcontractor rule):**
> `https://www.ecfr.gov/current/title-13/chapter-I/part-121/subpart-A/section-121.103`

## Related

- [[subcontracting-limits]] — FAR 52.219-14 text and threshold details
- [[hook-certification-fraud]] — often co-occurs with pass-through fraud
- [[usaspending-field-map]] — subaward API field names
- [[sam-entity-field-map]] — size classification fields
