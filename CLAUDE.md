# CLAUDE.md — FAR Oversight Knowledge Base

This file defines the schema, conventions, and workflow for AI sessions working with this
knowledge base.

## Purpose

Structured FAR knowledge organized for oversight and fraud detection. Every note answers one
investigator question: what rule was broken, how does data show it, and what legal consequence
follows? This is the **compiled analysis layer** — do not re-derive legal chains from scratch
when this layer is populated.

## Note Schema

Every `.md` file in `knowledge/` uses this frontmatter (required fields):

```yaml
---
name: <title>
description: <one line — what oversight question this answers>
type: orientation | context | hook | field-map
domain: competition | modifications | small-business | integrity | data-signatures | orientation
tags: [far-part-N, clause-number-alias, fraud-pattern-alias]
far_parts: [N, M]                # FAR Parts this note covers; [] if statute-only
far_version: "FAC-2025-06"       # FAC under which this note was last verified
created: YYYY-MM-DD
last_verified: YYYY-MM-DD
related:
  - "[[note-stem]]"
---
```

## Note Types

| Type | Purpose | Must be self-contained? |
|---|---|---|
| `orientation` | Navigation, coverage maps, versioning. No regulatory analysis. | Yes |
| `context` | Single FAR provision: what it requires, its data artifact, historical changes. | Yes |
| `hook` | Complete anomaly→legal chain for one fraud pattern. See structure below. | **Yes — no second fetch needed** |
| `field-map` | Maps database fields to the FAR obligations they record. | Yes |

## Hook Note Required Structure

Every file in `knowledge/hooks/` must contain all six of these sections, in order:

1. **Violation Definition** — the specific FAR obligation breached, in plain language
2. **Observable Data Signal** — field name, source database, what value indicates the violation
3. **Detection Rule** — concrete threshold or logic; generic pattern language only (no names)
4. **FCA Liability Chain** — FAR violation → false claim → 31 U.S.C. § 3729 subsection
5. **Enforcement Pattern** — what these cases look like; describe the pattern, not the company
6. **Limitations** — what public data cannot see; degree of whistleblower dependency

## Naming Conventions

- Filenames: hyphen-separated lowercase (`sole-source-exceptions.md`)
- **No company names anywhere in this repository**
- **No project-specific references** — this is a standalone resource
- Generic pattern language in examples: "a prime contractor with 200 reported employees when
  the applicable NAICS size standard ceiling is 150 employees"

## Domain Vocabulary

| `domain` value | Contents |
|---|---|
| `competition` | FAR Parts 5, 6, 13–15: competition requirements, sole-source, SAP |
| `modifications` | FAR Part 43: modification types, cardinal change doctrine |
| `small-business` | FAR Part 19 + SBA regulations: set-asides, size standards, certification |
| `integrity` | FAR Part 3, 41 U.S.C. ch. 87, 41 U.S.C. §2102: kickback, post-employment |
| `data-signatures` | Database field → FAR obligation mappings |
| `orientation` | Navigation, coverage map, threshold history, supplement overview |

## Currency Maintenance

1. After each Federal Acquisition Circular (FAC), run `scripts/verify-far-versions.py`
2. The script flags notes with `far_version` older than `CURRENT_FAC` in the script header
3. Review flagged notes against the FAC change summary; update content and `far_version`
4. `knowledge/orientation/threshold-history.md` is the canonical record of threshold changes —
   update it first after any FAC that changes SAT, MPT, or other dollar thresholds

## Key Files

| File | Purpose |
|---|---|
| `knowledge/_index.md` | Map of Content — the entry point for any AI session |
| `knowledge/orientation/coverage-map.md` | Which FAR Parts matter and why |
| `knowledge/orientation/threshold-history.md` | SAT/MPT by FAC effective date; historical analysis |
| `knowledge/hooks/` | Compiled anomaly→legal chains — primary analytical layer |
| `scripts/verify-far-versions.py` | FAC currency checker |

## Retrieval Convention

Every hook note and context note ends with a retrieval pointer in this format:

> **Clause text:** Retrieve via eCFR API — 48 CFR Part N, Section N.X
> `https://www.ecfr.gov/current/title-48/chapter-1/part-N/section-N.X`
> Or via ecfr-mcp: `lookup_far_clause(part=N, section="N.X")`

Do not store full clause text inline — FAR 2.0 is actively rewriting clause language.
