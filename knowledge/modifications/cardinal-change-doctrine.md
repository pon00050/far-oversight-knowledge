---
name: Cardinal Change Doctrine
description: The common-law doctrine that voids a modification requiring materially different work from what was competed; no fixed FAR dollar threshold; 50% heuristic for detection; T4C false-positive exclusion.
type: context
domain: modifications
tags: [cardinal-change, far-part-43, scope-creep, competition-requirement, gao, cofc, amendment-inflation, t4c-exclusion]
far_parts: [43]
far_version: "FAC-2025-06"
created: 2026-04-14
last_verified: 2026-04-14
related:
  - "[[modification-reason-codes]]"
  - "[[hook-scope-creep]]"
  - "[[sole-source-exceptions]]"
---

# Cardinal Change Doctrine

A "cardinal change" occurs when the government modifies a contract so drastically that the
contractor is effectively required to perform work materially different from what was originally
bargained for. Cardinal change = material breach of contract by the government, and — critically
for oversight purposes — the modified scope was obtained without the competition that should
have applied to it.

**There is no fixed dollar threshold or percentage in FAR Part 43.** The analysis is qualitative,
not mathematical. Courts and GAO apply a fact-specific test.

---

## Legal Test

**The standard (GAO/COFC):** Whether the work performed remains "essentially the same work
that the parties bargained for when the contract was awarded."

Factors courts consider:
- Did the modification add work outside the original scope description?
- Was the additional work foreseeable at the time of original competition?
- Did the change fundamentally alter the nature, complexity, or character of the work?
- Was the modification used to avoid re-competition that would otherwise apply?

**Competitive scope rule:** If the contract as modified is materially different from the
contract for which competition was held, the modified scope must be re-competed unless a
FAR 6.302 sole-source exception applies.

---

## Why This Matters for Fraud Detection

A vendor and a complicit contracting officer can agree to bid low on a competed contract,
win, and then use modifications to inflate the value without competition. Each modification
is filed as "within scope" (Code B), but the cumulative change makes the contract materially
different. The original competition serves as cover for what is effectively uncompeted work.

This pattern is distinct from legitimate "requirements contracts" where volume is genuinely
uncertain — here, the inflation is structured and the original bid was intentionally low.

---

## Detection Heuristic: The 50% Delta Flag

**No statutory or regulatory threshold exists**, but for detection purposes, a conservative
heuristic is:

> Flag contracts where cumulative B-type modification value / original award value > 0.50

This 50% flag reflects that US contract modification culture is more tolerant of scope changes
on complex contracts than many other procurement systems, especially in defense and R&D — where
requirements evolve and cost-reimbursement contracts are common.

**Applying the heuristic:**
1. For each `award_id_piid`, identify the base award (`modification_number` = 0 or null)
2. Sum all `federal_action_obligation` values for modifications with `action_type` = B
3. Exclude `action_type` E, F (T4C — see below) and G (option exercises)
4. If `sum(B-type mods)` / `original_obligation` > 0.50 → flag for review

**Note:** This is a screening threshold for prioritization, not a legal conclusion. Many
legitimate government contracts have modifications exceeding 50% — R&D contracts, cost-
reimbursement contracts, and multi-year service contracts routinely do.

---

## T4C False-Positive Exclusion

Terminate for Convenience (T4C, `action_type` = F) and Terminate for Default (`action_type` = E)
modifications produce large negative obligation values in USAspending data. A contract awarded
for $10M that is 80% terminated for convenience will show a large negative F-type modification
row. If E/F modifications are included in the scope-creep calculation, they produce false
negatives (cancelling out genuine inflation) and false positives (if the termination itself
looks like a large value change).

**Rule:** Exclude action_type E and F from all cumulative modification calculations.

**DOGE-era context (2025–2026):** Mass terminations-for-convenience of government contracts
occurred beginning late 2024. A spike in F-coded modifications in FY2025 data is attributable
to programmatic terminations, not fraud. Apply time-period filters accordingly.

---

## Option Exercise Distinction

`action_type` = G (exercise an option) is NOT a modification in the fraud-detection sense —
the option was priced at original award and its exercise is anticipated. Exclude G-type
modifications from cardinal-change detection. An option exercise that exceeds the priced option
value (i.e., the option was exercised but value increased beyond what was priced) is a B-type
modification issue, not a G-type.

---

## Clause Text Retrieval

> **FAR Part 43:**
> `https://www.ecfr.gov/current/title-48/chapter-1/part-43`
> **Cardinal change doctrine overview (external):**
> See GAO Bid Protest decisions; Cohen Seglias commentary at cohenseglias.com/contracting-database/cardinal-change/

## Related

- [[modification-reason-codes]] — reason code definitions and USAspending field structure
- [[hook-scope-creep]] — full anomaly→legal chain for amendment inflation
- [[sole-source-exceptions]] — re-competition requirements when scope changes
