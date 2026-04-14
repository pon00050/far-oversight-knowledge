# FAR Oversight Knowledge Base

A structured knowledge base for navigating the Federal Acquisition Regulation (FAR) from an
oversight and fraud-detection perspective. Organized for AI/LLM navigation.

## What This Is

Every existing FAR tool — commercial or open-source — is **contractor-facing**: it helps a
contractor understand what they must do. This repository is organized around the opposite
question: what did the contractor fail to do, what does that failure look like in data, and
what legal theory attaches?

That framing does not exist anywhere in open source. This repo is **oversight-facing** — built
for FCA plaintiff attorneys, Inspector General analysts, and procurement fraud researchers who
work from a flagged data anomaly backward to the legal violation, not forward from a compliance
checklist.

The data sources covered are public federal procurement databases: FPDS, USAspending, and
SAM.gov.

## Structure

| Layer | Directory | Contents |
|---|---|---|
| Navigation | `knowledge/orientation/` | Coverage map, threshold history, supplement overview |
| Competition rules | `knowledge/competition/` | FAR Parts 5, 6, 13–15: sole-source, J&A, SAP |
| Modifications | `knowledge/modifications/` | FAR Part 43: modification types, cardinal change |
| Small business | `knowledge/small-business/` | FAR Part 19, SBA regulations, certification requirements |
| Integrity statutes | `knowledge/integrity/` | Anti-Kickback Act, Procurement Integrity Act |
| **Detection hooks** | `knowledge/hooks/` | **Compiled anomaly→legal chains — the unique layer** |
| Data signatures | `knowledge/data-signatures/` | FPDS/USAspending/SAM.gov field-to-FAR maps |

## The Core Value: Hook Notes

`knowledge/hooks/` contains six notes — one per fraud pattern — that each compile the full
chain from data anomaly to legal liability in a single, self-contained file:

> **Data signal** → FAR obligation violated → detection rule → FCA liability theory →
> enforcement precedent pattern → limitations of public data

An FCA attorney or IG analyst currently reconstructs this chain from FAR text, SBA
regulations, and case law every time a flagged finding lands on their desk. The hook notes
pre-compile that work. An AI reading a hook note can produce a precise legal assessment
without re-deriving the chain from scratch.

**The precision difference this enables:**

Instead of: *"this vendor may have violated small business contracting rules"*

You get: *"this vendor's subaward concentration ratio of 0.73 to a large-business subawardee
on an SDVOSB set-aside contract triggers FAR 52.219-14, with FCA exposure under
31 U.S.C. §3729(a)(1)(A) per contract year"*

The six hook notes are the entire value proposition. Everything else is scaffolding that makes
them findable.

## The Field-Map Layer

`knowledge/data-signatures/` maps database fields to the FAR obligations they record. This
codifies institutional knowledge that currently lives in people's heads — for example:

- `extent_competed = C` in FPDS maps to a FAR 6.302 obligation and a J&A requirement
- `sbaBusinessTypeList[x].expirationDate` in the SAM.gov API maps to a recertification
  obligation under FAR 19.301-2
- `action_type = F` in USAspending is a Termination for Convenience modification and must be
  **excluded** from amendment chain inflation calculations to avoid false positives

Knowing which field records which obligation, and which fields produce false positives, is the
bridge between running a detection query and understanding what the result means.

## How to Use This

This repository is designed to be loaded into an AI session alongside procurement data. It is
not a standalone detection tool — it is the legal theory layer that sits above detection code
and explains what the flags mean.

**Mode 1 — Legal theory lookup:**
A detection pipeline flags a vendor with `extent_competed = C`, same contracting office,
6 awards in 18 months. You ask an AI: *"What's the legal theory on this?"* The AI navigates
`coverage-map.md` → `hook-sole-source-manipulation.md` and returns the specific FAR provision,
the data fields that evidence it, and the FCA exposure — without needing to re-derive the
chain.

**Mode 2 — Detection logic guidance:**
You are writing a SQL query to detect amendment inflation. You ask: *"Which USAspending field
is the modification reason code, and which values do I need to exclude to avoid T4C false
positives?"* The answer is in `modification-reason-codes.md` and `usaspending-field-map.md`.

**Mode 3 — Report drafting:**
When writing an outreach packet or assessment report for a finding, this repo functions as a
citation source. Instead of a general FCA reference, the report cites the specific clause,
the specific detection threshold that was crossed, and the enforcement precedent pattern.

**Mode 4 — Historical threshold calibration:**
A pipeline analyzing FY2022 contracts applies $250K as the Simplified Acquisition Threshold.
FY2026 contracts use $350K. `threshold-history.md` is the canonical reference for the correct
threshold per contract year — no hardcoded constants needed, and no risk of applying the wrong
value to a historical run.

## What This Is Not

This is not a detection tool. The detection logic (flagging, scoring, model outputs) lives in
the pipeline that consumes this repo as a knowledge layer. This repo explains what the flags
mean legally — it does not produce them.

The intended audience is small: FCA plaintiff attorneys, IG analytics teams, and procurement
fraud researchers. This is the honest scope. Usefulness to that audience is the success
condition — not adoption breadth.

## Quick Start

Open `knowledge/_index.md` for the Map of Content with three question-based reading paths.

## FAR Currency

Every note includes a `far_version` field with the Federal Acquisition Circular (FAC) under
which it was last verified. Check currency after each new FAC is published:

```bash
python scripts/verify-far-versions.py
```

**Current FAC:** FAC-2025-06 (effective October 1, 2025)
**FAR 2.0 status:** EO 14275 (April 2025) initiated major overhaul. Parts 1, 10, 34, 52
already updated; 49 more parts pending. Monitor Federal Register for changes.

## Clause Text

Raw clause text is not stored in this repository — FAR is actively changing (FAR 2.0 overhaul).
Each note includes a retrieval pointer. Recommended sources:

- **eCFR API**: `https://www.ecfr.gov/current/title-48/chapter-1/part-N/section-N.X`
- **ecfr-mcp**: [github.com/1102tools/ecfr-mcp](https://github.com/1102tools/ecfr-mcp) —
  MCP server with `lookup_far_clause`, `find_far_definition`, `get_cfr_structure` tools
- **GSA source**: [github.com/GSA/GSA-Acquisition-FAR](https://github.com/GSA/GSA-Acquisition-FAR)
  — official DITA/XML

## Scope

Covers base FAR (48 CFR Chapter 1) with targeted DFARS coverage for DOD-specific provisions.
Agency supplements (VAAR, GSAM, NASA FAR Supplement) are noted where they diverge materially
from base FAR. See `knowledge/orientation/supplement-overview.md`.

## License

MIT
