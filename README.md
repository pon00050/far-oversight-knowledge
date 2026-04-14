# FAR Oversight Knowledge Base

A structured knowledge base for navigating the Federal Acquisition Regulation (FAR) from an
oversight and fraud-detection perspective. Organized for AI/LLM navigation.

## What This Is

Most FAR tools help contractors **comply** with procurement rules. This repository is designed
for the opposite direction: helping investigators and analysts identify when procurement rules
were **violated**, what the data signatures look like in FPDS/USAspending/SAM.gov, and what
legal theory attaches to the violation under the False Claims Act.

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
