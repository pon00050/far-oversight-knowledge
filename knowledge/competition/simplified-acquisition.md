---
name: FAR Simplified Acquisition Procedures
description: FAR Part 13 SAP framework; reduced competition documentation below SAT; FPDS F/G codes; order splitting exploitation of the SAT boundary.
type: context
domain: competition
tags: [far-part-13, simplified-acquisition, sap, sat, order-splitting, far-13-003, extent-competed-f, extent-competed-g]
far_parts: [13]
far_version: "FAC-2025-06"
created: 2026-04-14
last_verified: 2026-04-14
related:
  - "[[threshold-history]]"
  - "[[extent-competed-codes]]"
  - "[[hook-order-splitting]]"
  - "[[coverage-map]]"
---

# FAR Simplified Acquisition Procedures

FAR Part 13 authorizes Simplified Acquisition Procedures (SAP) for acquisitions at or below
the Simplified Acquisition Threshold (SAT). SAP requires less documentation, fewer competition
steps, and can be executed faster than full competitive procedures. This reduced oversight
creates the exploitation surface for order splitting fraud.

---

## SAP Overview

**SAT (current):** $350,000 (effective October 1, 2025; see [[threshold-history]] for history)
**Applicable to:** Civilian agencies and DOD for commercial items ≤ SAT

Under SAP, contracting officers may:
- Solicit from a limited number of sources (FAR 13.106-1)
- Use simplified solicitation methods (oral, written, electronic)
- Skip the synopsis requirement that applies above SAT
- Award without formal sealed bidding or negotiation procedures

**Not permitted under SAP:**
- Splitting a known, unified requirement into multiple purchases to stay below SAT (FAR 13.003(c))
- Using SAP when the aggregate value of all known acquisitions for the same or similar items
  from the same source in the same fiscal year exceeds the SAT

---

## FAR 13.003(c) — The Anti-Splitting Prohibition

> "An agency shall not use a series of contracts to avoid the thresholds in this subchapter."

This is the direct statutory basis for order-splitting fraud detection. A contracting officer
who divides a unified requirement into pieces each below the SAT — knowing they come from the
same ultimate need — violates FAR 13.003(c). Each resulting order is obtained through an
improper procedure; each invoice is a false claim.

**The prohibition applies even if:**
- The individual orders are placed by different contracting officers
- The orders fall in different fiscal quarters
- The vendor is not aware the orders are being split

---

## FPDS Codes Produced by SAP

| Code | Meaning | Fraud Signal |
|---|---|---|
| F | Competed under SAP | Low — legitimate use; watch for clustering pattern |
| G | Not competed under SAP | High — SAP was used but without even the minimal SAP competition |

**G code above SAT:** A G-coded award above the applicable SAT is a data anomaly — SAP
procedures cannot lawfully apply above the SAT. Either the value was recorded incorrectly,
or the award was misclassified.

---

## Order Splitting Detection Logic

The core pattern: same vendor + same contracting office + multiple awards in a short period,
each below SAT, with a combined value that exceeds SAT (or the micro-purchase threshold for
smaller awards).

**Indicators that strengthen the signal:**
1. Awards fall within the same fiscal quarter
2. Award descriptions are similar or identical (same supply/service type)
3. No competition documentation between awards (all F or G coded)
4. Combined value would have triggered a higher J&A approval tier (> $750K)

**Indicators that weaken the signal (legitimate explanations):**
1. Requirement is genuinely recurring and not aggregatable (e.g., emergency supplies)
2. Awards span multiple fiscal years with separate budget appropriations
3. Awards are for distinctly different items despite same vendor

See [[hook-order-splitting]] for the complete detection rule and FCA chain.

---

## Micro-Purchase Threshold Interaction

The Micro-Purchase Threshold (MPT — currently $15,000 for civilian agencies, $10,000 for DOD;
see [[threshold-history]]) creates a second tier below SAP. Purchases below MPT can be made
from a single source with no competition at all. The same anti-aggregation logic applies:
splitting a requirement into micro-purchases to avoid SAP documentation is prohibited.

---

## Clause Text Retrieval

> **FAR Part 13:**
> `https://www.ecfr.gov/current/title-48/chapter-1/part-13`
> **FAR 13.003(c) (anti-splitting prohibition):**
> `https://www.ecfr.gov/current/title-48/chapter-1/part-13/section-13.003`
> Via ecfr-mcp: `lookup_far_clause(part=13, section="13.003")`

## Related

- [[threshold-history]] — SAT/MPT values by FAC effective date
- [[extent-competed-codes]] — F/G codes produced by SAP
- [[hook-order-splitting]] — full anomaly→legal chain for order splitting
