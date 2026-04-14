---
name: Anti-Kickback Act
description: 41 U.S.C. ch. 87 prohibition; FAR 3.502 implementation; FCA parallel civil liability for kickback-tainted claims; proxy detection signals from public procurement data.
type: context
domain: integrity
tags: [anti-kickback-act, far-3-502, kickback, false-claims-act, fca-parallel, 41-usc-87, procurement-fraud, co-relationship]
far_parts: [3]
far_version: "FAC-2025-06"
created: 2026-04-14
last_verified: 2026-04-14
related:
  - "[[procurement-integrity-act]]"
  - "[[hook-kickback-indicators]]"
  - "[[sole-source-exceptions]]"
  - "[[extent-competed-codes]]"
---

# Anti-Kickback Act

The Anti-Kickback Act (41 U.S.C. Chapter 87) prohibits anyone from offering, soliciting, or
accepting anything of value ("a kickback") to improperly obtain or reward favorable treatment
in connection with a federal prime contract or subcontract. It also bars contractors from
including kickback costs in prices charged to the government.

FAR 3.502 implements the statute.

---

## What the Statute Prohibits

**Definition of "kickback" (41 U.S.C. § 8701):**
Any money, fee, commission, credit, gift, gratuity, thing of value, or compensation of any
kind given, directly or indirectly, to a prime contractor, prime contractor employee, subcontractor,
or subcontractor employee for the purpose of improperly obtaining or rewarding favorable
treatment in connection with a prime contract or subcontract.

**Three prohibited acts:**
1. **Offering or providing** a kickback
2. **Soliciting or accepting** a kickback
3. **Including** the kickback cost in the price charged to the government

---

## Criminal and Civil Penalties

**Criminal:** Violations are a federal crime (referenced in 18 U.S.C.). Penalty: fine plus
imprisonment up to 10 years.

**Civil:** 
- Twice the amount of the kickback, per 41 U.S.C. § 8706
- In addition to any criminal penalties

**FCA parallel liability:** Congress intended that any claim tainted by a kickback is rendered
"false" and ineligible for payment — creating parallel False Claims Act civil liability of 3×
the contract value, independent of the Anti-Kickback Act's own civil penalties.

The practical significance: FCA's treble damages (3× the contract value for multi-million dollar
contracts) substantially exceed the Anti-Kickback Act's per-kickback civil penalties, making
FCA the more powerful enforcement tool for large contracts.

---

## Proxy Detection Signals from Public Data

Kickback evidence (financial transfers, communications, agreements) is not in public procurement
data. However, the relationship patterns that typically accompany kickbacks produce observable
signals:

**Signal 1 — Repeated sole-source, same CO + same vendor:**
A contracting officer who receives kickbacks from a vendor will route awards to that vendor
repeatedly. The FPDS pattern: same contracting office + same vendor + multiple C/G-coded awards
over time, without competitive history. This is a relationship flag, not proof of kickback.

**Signal 2 — Pricing above market benchmark:**
Kickback costs are often passed back to the government through inflated pricing. If a vendor's
prices on sole-source awards consistently exceed benchmark prices for the same NAICS/PSC codes,
this may reflect kickback cost pass-through.

**Signal 3 — Subcontractor concentration (passthrough component):**
Some kickback schemes involve a prime directing work to a subcontractor that funnels money back
to a government employee. High subaward concentration to a single sub, combined with sole-source
awards, raises the joint probability of an integrity violation.

**Signal 4 — CO departure + award to new employer:**
A contracting officer who awards a contract to a company then joins that company shortly after
triggers the Procurement Integrity Act 1-year bar (see [[procurement-integrity-act]]). Public
FPDS data shows the award; CO departure requires FOIA or internal agency records. The timing
correlation is detectable when the CO's name is in FPDS and employment records are public.

---

## Limitations

All of the above are proxy signals only. The actual kickback — the financial transfer, the
agreement, the quid pro quo — is not in any public database. Kickback investigation requires:
- Financial records (bank transfers, company payments)
- Internal communications (email, messages)
- Witness cooperation or whistleblower reporting

These signals are appropriate for prioritizing investigation targets, not for building a fraud
case without further development.

---

## Clause Text Retrieval

> **FAR 3.502 (Kickbacks):**
> `https://www.ecfr.gov/current/title-48/chapter-1/part-3/subpart-3.5/section-3.502`
> **41 U.S.C. Chapter 87 (Anti-Kickback Act):**
> `https://www.law.cornell.edu/uscode/text/41/subtitle-I/division-B/chapter-87`

## Related

- [[procurement-integrity-act]] — post-employment bars and source selection information
- [[hook-kickback-indicators]] — full anomaly→legal chain for kickback proxy detection
- [[sole-source-exceptions]] — the competition failures that often accompany kickbacks
