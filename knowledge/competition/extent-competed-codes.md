---
name: FPDS Extent Competed Codes
description: A/B/C/D/E/F/G code definitions; C and G as primary sole-source fraud flags; de facto sole-source detection using code A with one offer.
type: context
domain: competition
tags: [fpds, extent-competed, far-part-6, far-part-13, sole-source, de-facto-sole-source, not-competed, competed-under-sap]
far_parts: [6, 13]
far_version: "FAC-2025-06"
created: 2026-04-14
last_verified: 2026-04-14
related:
  - "[[sole-source-exceptions]]"
  - "[[simplified-acquisition]]"
  - "[[justification-approval]]"
  - "[[hook-sole-source-manipulation]]"
  - "[[fpds-field-map]]"
---

# FPDS Extent Competed Codes

The FPDS `extent_competed` field records the competition outcome for each contract action.
It is present in the USAspending bulk CSV (`Contracts_PrimeTransactions`) and in direct
FPDS queries. This field is the primary data artifact of FAR Part 6 competition requirements.

---

## Code Definitions

| Code | Full Name | Sole-Source? | FAR Basis |
|---|---|---|---|
| **A** | Full and Open Competition | No | FAR 6.1 |
| **B** | Not Available for Competition | Yes (implicit) | FAR 6.302-5 (statutory) |
| **C** | Not Competed | **Yes — primary fraud flag** | FAR 6.302 exceptions |
| **D** | Full and Open Competition after Exclusion of Sources | No | FAR 6.2 |
| **E** | Follow On to Competed Action (FAR 6.302-1) | No | FAR 6.302-1(a)(2)(i) |
| **F** | Competed under SAP | No | FAR 13 |
| **G** | Not Competed under SAP | **Yes — primary fraud flag** | FAR 13.106-1(b) |

**Primary fraud flags: C and G.** These are the codes that directly record that a contract
was awarded without competition. Code B should also be reviewed but is less common in fraud
patterns.

---

## Anomaly Detection Rules

### Rule 1: Code C/G + numberOfOffersReceived > 0
A sole-source award should have zero competing offers by definition. If `numberOfOffersReceived`
is 1 or more on a C/G-coded award, it is a data anomaly indicating either: the award was filed
incorrectly, or competition occurred but was suppressed in the record.

### Rule 2: Code A + numberOfOffersReceived = 1 (de facto sole source)
An award filed as "Full and Open Competition" (A) but with only one offer received is a
**de facto sole source** — competition was held but only one vendor participated, which the
contracting office may have known in advance. This is a weaker signal than C/G but significant
when it occurs repeatedly for the same vendor from the same office.

**Detection rule:** Flag if `extent_competed` = A AND `numberOfOffersReceived` = 1 AND same
vendor wins from same contracting office across ≥ 3 contracts. Suggests barriers to entry
or advance information to preferred vendor.

### Rule 3: Repeated C/G codes, same vendor, same contracting office
FAR 6.302-1 (only one responsible source) is the most commonly cited justification. But if the
same vendor is repeatedly the "only source" from the same contracting office, this pattern
warrants review — legitimate sole-source situations are usually time-limited or technology-specific.

**Detection rule:** Same vendor + same contracting office + ≥ 3 C-coded awards in 24 months,
total value > $1M → flag for investigation.

### Rule 4: Code G above SAT
Code G ("Not Competed under SAP") is only appropriate for awards **below** the Simplified
Acquisition Threshold (currently $350,000; see [[threshold-history]]). A G-coded award above
the SAT is a data error or misfiled award — it should be C-coded if truly not competed, and
the value should be below SAT to legitimately use SAP procedures.

---

## Code E — Follow-On to Competed Action

Code E is legitimate when: original contract was competed, break in continuity would cause
unacceptable delay, and the sole-source justification documents this. It becomes a fraud signal
when: Code E is used without a prior competed contract (no competitive history), or it extends
for multiple consecutive cycles without any re-competition.

---

## Relationship to reasonNotCompeted Field

`extent_competed` = C or G records that competition did not occur. The companion field
`other_than_full_and_open_competition_code` (also `reasonNotCompeted` in USAspending API)
records **which FAR 6.302 exception was cited**. Both fields should be present for any C-coded
award. Missing `reasonNotCompeted` on a C-coded award is itself an anomaly.

---

## Clause Text Retrieval

> **FAR 6.102 (Competition requirements):**
> `https://www.ecfr.gov/current/title-48/chapter-1/part-6/subpart-6.1/section-6.102`
> **FPDS data dictionary for extent_competed:**
> `https://www.fpds.gov/help/Extent_Competed.htm`

## Related

- [[sole-source-exceptions]] — the seven FAR 6.302 exceptions that justify code C
- [[simplified-acquisition]] — FAR Part 13 procedures that produce code F and G
- [[justification-approval]] — J&A content requirements for code C awards
- [[hook-sole-source-manipulation]] — complete anomaly→legal chain
- [[fpds-field-map]] — full FPDS field → FAR obligation map
