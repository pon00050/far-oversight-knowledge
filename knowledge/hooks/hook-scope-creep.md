---
name: Detection Hook — Scope Creep / Amendment Inflation
description: Complete anomaly-to-legal chain for amendment inflation fraud; FAR Part 43 cardinal change doctrine; 50% delta heuristic; T4C exclusion; FCA claim for out-of-scope work; DOGE-era T4C context.
type: hook
domain: modifications
tags: [scope-creep, amendment-inflation, cardinal-change, far-part-43, modification-reason-code-b, t4c-exclusion, 50-percent-threshold, false-claims-act, doge-era]
far_parts: [43]
far_version: "FAC-2025-06"
created: 2026-04-14
last_verified: 2026-04-14
related:
  - "[[fca-doctrine]]"
  - "[[modification-reason-codes]]"
  - "[[cardinal-change-doctrine]]"
  - "[[sole-source-exceptions]]"
  - "[[hook-sole-source-manipulation]]"
  - "[[usaspending-field-map]]"
  - "[[fpds-field-map]]"
---

# Detection Hook — Scope Creep / Amendment Inflation

---

## Violation Definition

**FAR Part 43 + cardinal change doctrine:** The government may modify an existing contract
for work that is within the original scope. However, if cumulative modifications make the
contract "materially different" from the competed original, the modified scope required its
own competition. Using modifications to add work that should have been competed separately
is a circumvention of FAR Part 6's competition requirements.

The fraud pattern: a vendor and a complicit contracting officer conspire to win a competed
contract with a low bid, then use modifications (filed as "within scope") to inflate the value
to its true, intended amount — all without the re-competition that would have applied to the
additional work if it had been separately procured.

**Alternative motive (without conspiracy):** A contracting officer who simply finds re-competition
inconvenient may file modifications that incrementally expand scope rather than initiating new
procurements. This lacks the kickback dimension but still violates competition requirements.

---

## Observable Data Signal

Each USAspending row represents either a base award or a modification. Reconstruction of the
amendment chain requires grouping rows by `award_id_piid` and summing modification obligations
by type.

**Key fields:**
| Field | Source | Role |
|---|---|---|
| `award_id_piid` | USAspending | Groups base award + all modifications |
| `modification_number` | USAspending | Sequence; "0" or blank = base award |
| `action_type` | USAspending | A–M modification reason codes |
| `federal_action_obligation` | USAspending | Dollar value of this row |
| `base_and_all_options_value` | USAspending | Running total (use to verify reconstruction) |

**Inflation signal:**
- Base award: `modification_number` = 0 or blank, `action_type` = null
- Scope modifications: `action_type` = B (supplemental agreement, within scope)
- **Flag:** sum(B-type `federal_action_obligation`) / base award value > 0.50

---

## Detection Rule

**Step 1 — Reconstruct amendment chain:**
```
For each award_id_piid:
  base_value    = federal_action_obligation where modification_number = "0" (or first row)
  scope_mods    = sum(federal_action_obligation) where action_type = "B"
  inflation_ratio = scope_mods / base_value
```

**Step 2 — Exclude T4C and administrative modifications:**
```
EXCLUDE action_type IN ("E", "F", "C", "G", "J", "K", "M")
  -- E: Terminate for Default
  -- F: Terminate for Convenience (T4C — can create large negative obligations)
  -- C: Funding only (administrative)
  -- G: Option exercise (anticipated, priced at award)
  -- J/K/M: Administrative (novation, close out, other admin)
```

**Step 3 — Flag:**
```
Flag if inflation_ratio > 0.50
  AND base_value > $1,000,000   (or applicable floor for signal quality)
  AND extent_competed ∈ {C, G}  (original award was sole-source — no baseline competition
                                  to claim the modifications are "within scope" of a fair
                                  competitive price)
```

**Highest-confidence signal:** A sole-source base award (C/G coded) with > 50% B-type
modification inflation is the cleanest pattern — the original award had no competitive price
anchor, so "scope" determination was at the CO's sole discretion.

---

## FCA Liability Chain

1. Original contract was competitively awarded for a defined scope
2. Modifications add work that would not have been within a reasonable reading of the original scope
3. The CO certifies each modification as "within scope" (Code B) — a false certification
4. The additional work is performed; vendor submits invoices for the modification value
5. Each invoice for out-of-scope work is a false claim — it was paid under a contract that
   should not have covered this work
6. **31 U.S.C. § 3729(a)(1)(A) and (a)(1)(B):** false claim + false statement (the Code B
   certification that the work is within scope)

**The competitive scope rule** provides the legal underpinning: if the contract as modified
is materially different from what was competed, the modified scope constitutes an uncompeted
purchase — regardless of whether it was labeled a "modification."

---

## DOGE-Era Context (2025–2026)

Beginning in late 2024 and through 2025, mass Terminations for Convenience (T4C) of government
contracts occurred as part of federal cost-reduction initiatives. FY2025 FPDS data will show
a spike in `action_type` = F (Terminate for Convenience) modifications across many agencies.

**Impact on detection:**
- Inflation ratio calculations that include F-type modifications will show false negatives
  (large negative F-type obligations cancel out B-type inflation)
- Do NOT include F-type modifications in the inflation ratio — exclude per Step 2 above
- A surge in F-coded modifications in FY2025 is programmatic, not fraud-related
- Flag the T4C spike for awareness; do not use it as a fraud signal

---

## Enforcement Pattern

Amendment inflation fraud is frequently identified in DOD IG and GAO audits. Common findings:

- Contracts awarded competitively at modest values, then modified repeatedly to several times
  the original value, with scope expansions that a reasonable reader would consider new work
- The pattern is often only visible in aggregate — each individual modification appears small
  relative to the total contract, but the cumulative series shows systematic inflation
- Enforcement tends to focus on cases where internal communications show prior agreement on
  the total intended value (the original bid was a "foot in the door" strategy)

---

## Limitations

**What public data cannot show:**
- Whether the scope expansions were known in advance (the "foot in the door" intent)
- The actual content of the modifications (work description is not in FPDS bulk data)
- Whether the CO independently evaluated scope vs. relied on vendor representations

**High false-positive rate in R&D and cost-reimbursement:** Research and development contracts
routinely have modifications exceeding 50% — cost-reimbursement type contracts have inherent
value uncertainty. Apply contract type filters (exclude cost-plus contract types) to reduce
false positive rate in R&D-heavy agencies (DOE, NIH, DARPA).

**Option exercise exclusion matters:** G-type option exercises often represent large dollar
values that look like scope inflation. Correctly excluding them is essential.

---

## Clause Text Retrieval

> **FAR Part 43 (Contract Modifications):**
> `https://www.ecfr.gov/current/title-48/chapter-1/part-43`
> **FAR 43.103 (Types of modifications):**
> `https://www.ecfr.gov/current/title-48/chapter-1/part-43/section-43.103`

## Related

- [[modification-reason-codes]] — A–M codes; T4C and option exclusions
- [[cardinal-change-doctrine]] — legal test; no fixed FAR threshold; qualitative analysis
- [[hook-sole-source-manipulation]] — when the original award was also not competed
