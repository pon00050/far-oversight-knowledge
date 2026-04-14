---
name: FAR Sole-Source Exceptions — Part 6.302
description: Seven statutory circumstances permitting award without full and open competition; J&A written document obligation; FPDS data artifacts for each exception type.
type: context
domain: competition
tags: [far-part-6, sole-source, 6.302, justification-and-approval, not-competed, extent-competed-c, far-6-302-1, far-6-302-2]
far_parts: [6]
far_version: "FAC-2025-06"
created: 2026-04-14
last_verified: 2026-04-14
related:
  - "[[extent-competed-codes]]"
  - "[[justification-approval]]"
  - "[[hook-sole-source-manipulation]]"
  - "[[coverage-map]]"
---

# FAR Sole-Source Exceptions — Part 6.302

FAR Part 6 (Competition Requirements) requires full and open competition for all acquisitions
unless a specific statutory exception applies. FAR Subpart 6.3 defines seven circumstances
that permit award without competition. Each requires a written Justification and Approval (J&A)
document (FAR 6.303) before contract award.

A false or unsupported J&A is a false statement under 31 U.S.C. § 3729(a)(1)(B), creating
False Claims Act exposure for each award made under it.

---

## The Seven Exceptions

| FAR Subpart | Statutory Authority | Common Name | FPDS Mapping |
|---|---|---|---|
| 6.302-1 | 41 U.S.C. § 3304(a)(1) | Only one responsible source | C + reasonNotCompeted = UNQ |
| 6.302-2 | 41 U.S.C. § 3304(a)(2) | Unusual and compelling urgency | C + reasonNotCompeted = URG |
| 6.302-3 | 41 U.S.C. § 3304(a)(3) | Industrial mobilization / expert services | C |
| 6.302-4 | 41 U.S.C. § 3304(a)(4) | International agreement | C |
| 6.302-5 | 41 U.S.C. § 3304(a)(5) | Authorized or required by statute | C or B |
| 6.302-6 | 41 U.S.C. § 3304(a)(6) | National security | C (may be classified) |
| 6.302-7 | 41 U.S.C. § 3304(a)(7) | Public interest | C (requires agency head approval) |

**Most common in fraud cases:** 6.302-1 (only one source) and 6.302-2 (urgency). These are
the most subjective exceptions and the most frequently cited in IG and GAO audit findings on
unsupported sole-source awards.

---

## FPDS Field: `other_than_full_and_open_competition_code`

Also known as `reasonNotCompeted` in the USAspending API; `OtherThanFullAndOpenCompetition`
in FPDS documentation. Confirmed present in `Contracts_PrimeTransactions` bulk CSV.

| Code | Meaning | FAR Authority |
|---|---|---|
| UNQ | Unique source (only one responsible source) | 6.302-1(b)(1) |
| URG | Unusual and compelling urgency | 6.302-2 |
| MG | Industrial mobilization | 6.302-3 |
| IA | International agreement | 6.302-4 |
| OT | Authorized by statute | 6.302-5 |
| NS | National security | 6.302-6 |
| PI | Public interest | 6.302-7 |
| BND | Brand name only | FAR 11.105 |
| FOC | Follow-on contract for continued development | FAR 6.302-1(a)(2)(i) |
| (blank) | Full and open competition | N/A |

**Anomaly signals:**
- `reasonNotCompeted` = URG on multiple contracts over many months → urgency cannot be chronic
- `reasonNotCompeted` = UNQ without supporting market research → contestable at GAO
- Any non-blank value with `numberOfOffersReceived` > 1 → data anomaly (competition occurred but
  sole-source code was used, or vice versa)

---

## J&A Approval Thresholds

FAR 6.304 requires approval at progressively senior levels as dollar value increases:

| Contract Value | J&A Approval Authority |
|---|---|
| ≤ $750,000 | Contracting Officer (CO) |
| > $750,000 – $15,000,000 | Head of Contracting Activity (HCA) or designee |
| > $15,000,000 – $75,000,000 | Senior Procurement Executive (SPE) or designee |
| > $75,000,000 | SPE (non-delegable) |

**Oversight implication:** Awards below $750K sole-source require only CO approval — the lowest
oversight level. Structuring awards below $750K avoids senior review of the J&A.

---

## Follow-On Contract Exception (6.302-1(a)(2)(i))

A follow-on award to a sole-source incumbent can be justified under 6.302-1 when: breaking
continuity would cause unacceptable delays, and the work was originally competed. Legitimate
in theory; often misused to extend a relationship without competition.

**Detection signal:** Same vendor receiving consecutive sole-source awards under
`reasonNotCompeted` = FOC or UNQ over multiple years, where original award was also sole-source
(no competitive history to rely on).

---

## Clause Text Retrieval

> **FAR Part 6:** `https://www.ecfr.gov/current/title-48/chapter-1/part-6`
> **FAR 6.302-1:** `https://www.ecfr.gov/current/title-48/chapter-1/part-6/subpart-6.3/section-6.302-1`
> Via ecfr-mcp: `lookup_far_clause(part=6, section="6.302-1")`

## Related

- [[extent-competed-codes]] — A/B/C/D/E/F/G codes that record competition outcome
- [[justification-approval]] — J&A content requirements and what a false J&A looks like
- [[hook-sole-source-manipulation]] — complete anomaly→legal chain for sole-source fraud
