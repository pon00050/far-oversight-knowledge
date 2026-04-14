---
name: Detection Hook — Sole-Source Manipulation
description: Complete anomaly-to-legal chain for sole-source fraud; FAR 6.302 J&A obligation; extent_competed C/G signals; de facto sole source (code A + one offer); FCA §3729(a)(1)(B) false statement.
type: hook
domain: competition
tags: [sole-source, far-6-302, extent-competed-c, extent-competed-g, justification-and-approval, de-facto-sole-source, vendor-concentration, false-statement, fca-3729-a-1-b]
far_parts: [6, 13, 15]
far_version: "FAC-2025-06"
created: 2026-04-14
last_verified: 2026-04-14
related:
  - "[[fca-doctrine]]"
  - "[[sole-source-exceptions]]"
  - "[[extent-competed-codes]]"
  - "[[justification-approval]]"
  - "[[hook-order-splitting]]"
  - "[[hook-kickback-indicators]]"
  - "[[fpds-field-map]]"
---

# Detection Hook — Sole-Source Manipulation

---

## Violation Definition

**FAR Part 6** requires full and open competition for all federal acquisitions unless a specific
FAR 6.302 exception applies and is documented in a written Justification and Approval (J&A).

Sole-source manipulation occurs when a contracting officer:
1. Awards a contract without competition under a cited FAR 6.302 exception
2. But the factual basis for the exception does not exist — the J&A is false or fabricated
3. Or creates conditions that manufacture the appearance of a sole-source necessity (e.g.,
   specifications written around a specific vendor, short deadlines designed to exclude
   competitors)

A second form — de facto sole source — occurs when competition is nominally held but the
competitive environment is designed or structured so only one vendor can win, and the award
is filed as "Full and Open Competition" (extent_competed = A).

---

## Observable Data Signal

**Primary (explicit sole-source):**
| Signal | Source Field | Threshold |
|---|---|---|
| Award coded not-competed | `extent_competed` = C or G | Flag every occurrence |
| Same vendor concentration | Same vendor UEI + same contracting office | ≥ 3 C/G awards in 24 months |
| Urgency exception overuse | `reasonNotCompeted` = URG across multiple contracts | Chronic urgency is contradictory |
| High aggregate value | Sum of C/G awards to same vendor | > $1M from same office in 24 months |

**Secondary (de facto sole source):**
| Signal | Source Field | Threshold |
|---|---|---|
| Competitive filing, one offer | `extent_competed` = A AND `numberOfOffersReceived` = 1 | Flag if recurring: same vendor ≥ 3× |
| Small offeror pool | `numberOfOffersReceived` ≤ 2 | Combined with same-vendor wins |

---

## Detection Rule

**Explicit sole-source pattern:**
```
Flag if:
  extent_competed ∈ {C, G}
  AND same vendor UEI (awardee_uei)
  AND same contracting_office_code
  AND count ≥ 3 in 24-month window
  AND sum(federal_action_obligation) > $1,000,000
```

**De facto sole source:**
```
Flag if:
  extent_competed = A
  AND numberOfOffersReceived = 1
  AND same vendor wins ≥ 3 of these competitions
  AND same contracting_office_code
```

**J&A anomaly flag:**
```
Flag if:
  extent_competed = C
  AND (reasonNotCompeted is null OR reasonNotCompeted = URG)
  AND action_date > 90 days after another URG-coded award to same vendor
```
(Urgency that persists for more than one procurement cycle is legally questionable — urgency
under FAR 6.302-2 must arise from circumstances not reasonably foreseeable.)

---

## FCA Liability Chain

**Path 1 — False J&A (§ 3729(a)(1)(B)):**
1. CO certifies in J&A that FAR 6.302 exception applies (e.g., "only one responsible source")
2. Market research for the J&A was fabricated or never conducted
3. J&A is a false written statement material to the resulting contract
4. Contract is awarded; vendor submits invoices
5. Each invoice is a claim; the J&A is the false statement that made it payable
6. **31 U.S.C. § 3729(a)(1)(B):** knowingly makes or uses a false record or statement
   material to a false or fraudulent claim

**Path 2 — False award certification (§ 3729(a)(1)(A)):**
If the vendor actively participated in creating the false sole-source justification (e.g.,
by providing misleading technical information to the CO, or agreeing to write specifications
that exclude competitors), the vendor is also liable under § 3729(a)(1)(A) as a co-participant
in the false claim.

**FCA recovery potential:** 3× the contract value + per-claim civil penalties ($13,946–$27,894
per false claim as of 2024 adjustment, 28 C.F.R. § 85.5).

---

## Enforcement Pattern

GAO Bid Protest decisions regularly find that agencies: (1) used specifications that were
de facto brand-name-only without FAR 11.105 justification, (2) issued sole-source awards
based on J&As that cited urgency for requirements that should have been planned in advance,
or (3) relied on a prior vendor's incumbency as a substitute for market research.

DOJ/IG enforcement cases involving explicit sole-source manipulation typically require either
a whistleblower with internal evidence (showing the CO knew competition was possible) or a
communication record. Statistical patterns alone have been used to initiate investigation and
subpoena communications, but rarely to close the FCA case without non-public corroboration.

---

## Limitations

**What public data cannot show:**
- Whether the CO knew the J&A basis was false (the scienter element)
- Whether market research was actually conducted (market research reports are in the
  contracting file, not in FPDS/USAspending)
- Whether specifications were written to exclude specific competitors

**Whistleblower dependency:** High for prosecution — but low for investigative prioritization.
Statistical patterns are effective at surfacing the candidates; insider evidence closes the case.

**Legitimate sole-source situations:** Specialized technical services, classified programs,
national security requirements, follow-on to previously competed work (with genuine continuity
need) are all legitimate. High false-positive rate without J&A text review.

---

## Clause Text Retrieval

> **FAR Part 6 (Competition Requirements):**
> `https://www.ecfr.gov/current/title-48/chapter-1/part-6`
> **FAR 6.302-1 (Only one responsible source):**
> `https://www.ecfr.gov/current/title-48/chapter-1/part-6/subpart-6.3/section-6.302-1`

## Related

- [[sole-source-exceptions]] — all seven FAR 6.302 exceptions with FPDS mappings
- [[justification-approval]] — J&A content requirements
- [[hook-order-splitting]] — splitting to stay below SAT and avoid J&A requirement
- [[hook-kickback-indicators]] — kickbacks as the motive behind repeat sole-source patterns
