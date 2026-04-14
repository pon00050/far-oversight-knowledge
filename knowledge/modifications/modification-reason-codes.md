---
name: FAR Contract Modification Types and Reason Codes
description: FAR Part 43 bilateral vs. unilateral modification types; A–M reason codes in FPDS; action_type field in USAspending; T4C false-positive identification.
type: context
domain: modifications
tags: [far-part-43, contract-modifications, reason-codes, action-type, fpds, bilateral, unilateral, t4c, terminate-for-convenience]
far_parts: [43]
far_version: "FAC-2025-06"
created: 2026-04-14
last_verified: 2026-04-14
related:
  - "[[cardinal-change-doctrine]]"
  - "[[hook-scope-creep]]"
  - "[[fpds-field-map]]"
  - "[[usaspending-field-map]]"
---

# FAR Contract Modification Types and Reason Codes

FAR Part 43 governs changes to existing contracts. Every modification is recorded as a separate
row in USAspending/FPDS, with a reason code identifying the type of change. Scope-creep fraud
involves using modifications to add work that should have been competed separately; detecting
it requires reading reason codes alongside cumulative value changes.

---

## Two Types of Modifications (FAR 43.103)

**Bilateral (supplemental agreement):** Requires contractor signature. Used for any negotiated
change — adding work within or outside scope, changing terms, adjusting price.

**Unilateral:** Issued by contracting officer alone, without contractor signature. Limited to:
- Administrative changes (e.g., changes to appropriations data, payment office)
- Exercise of an option clause
- Change orders within the Changes Clause
- Termination for default or convenience

Unilateral modifications that add work outside these categories are themselves a procedural
violation — the contractor's right to negotiate was bypassed.

---

## Reason Codes (FPDS `reasonForModification` / USAspending `action_type`)

| Code | Name | Type | Fraud Relevance |
|---|---|---|---|
| **A** | Additional Work (new agreement, not related to original) | Bilateral | HIGH — adding uncompeted work beyond original scope |
| **B** | Supplemental Agreement for work within scope | Bilateral | HIGH — scope creep; cardinal change risk when value is large |
| **C** | Funding Only Action | Unilateral | Low — administrative budget adjustment |
| **D** | Change Order | Unilateral | MEDIUM — within Changes Clause scope; watch for cumulative value |
| **E** | Terminate for Default (complete or partial) | Unilateral | False-positive risk in amendment chain detection (exclude) |
| **F** | Terminate for Convenience (complete or partial) | Unilateral | **False-positive risk** — large negative obligations; exclude from scope inflation calc |
| **G** | Exercise an Option | Unilateral | Low — legitimate if option was priced at award |
| **H** | Definitize Letter Contract | Bilateral | MEDIUM — definitization of undefinitized contract action (UCA) |
| **J** | Novation Agreement | Bilateral | Low — administrative (contractor name/ownership change) |
| **K** | Close Out | Bilateral | Low — administrative |
| **L** | Definitize Change Order | Bilateral | MEDIUM — finalizing a previously issued change order |
| **M** | Other Administrative Action | Unilateral | Low — miscellaneous administrative |

---

## Codes Most Relevant to Scope-Creep Detection

**Code B (Supplemental Agreement within scope):**
The highest-signal code for amendment inflation. A B-type modification officially stays "within
scope" — the contracting officer certifies the work is related to the original contract. But a
B modification that increases contract value by 50%+ suggests the "scope" determination was
pretextual and the modified contract is materially different from the competed original.

**Code A (Additional Work — new agreement):**
An A-type modification acknowledges the new work is NOT related to the original contract.
This should trigger a new competition requirement. If an A-type modification is used instead
of a new competed contract, it is a direct competition violation.

**Codes E and F (Terminate for Default/Convenience):**
T4C (terminate for convenience) modifications produce large negative obligation values in the
USAspending data — a contract value of $10M may drop to $2M via an F-code modification as
the government terminates work. These must be excluded from cumulative modification value
calculations; otherwise they generate false positives in scope-creep detection.

---

## USAspending Data Structure

Each modification to a contract appears as a separate row in `Contracts_PrimeTransactions`.
The original award has `action_type` = null or blank in some exports. Key fields for
modification analysis:

| USAspending Field | FPDS Equivalent | Notes |
|---|---|---|
| `action_type` | `reasonForModification` | A–M codes above |
| `modification_number` | `modificationNumber` | Sequential; base award = "0" or "00" |
| `federal_action_obligation` | `obligatedAmount` | Dollar value of this modification only (can be negative) |
| `base_and_all_options_value` | `baseAndAllOptionsValue` | Running total contract value including all mods |
| `award_id_piid` | `contractID` | Links modifications to their base contract |

**Reconstructing amendment chain:** Group by `award_id_piid`, sort by `modification_number`,
sum `federal_action_obligation` for B-type mods only (exclude C, E, F, G, K, M for scope
analysis).

---

## Clause Text Retrieval

> **FAR Part 43:**
> `https://www.ecfr.gov/current/title-48/chapter-1/part-43`
> **FAR 43.103 (types of modifications):**
> `https://www.ecfr.gov/current/title-48/chapter-1/part-43/section-43.103`

## Related

- [[cardinal-change-doctrine]] — the legal test for when a modification exceeds permissible scope
- [[hook-scope-creep]] — full anomaly→legal chain for modification inflation
- [[fpds-field-map]] — complete FPDS field map
- [[usaspending-field-map]] — USAspending bulk CSV column names
