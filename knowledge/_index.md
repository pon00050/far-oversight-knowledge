---
name: Knowledge Index
type: moc
description: Map of Content for the FAR Oversight Knowledge Base — organized by domain with three question-based reading paths.
created: 2026-04-14
last_updated: 2026-04-14
---

# FAR Oversight Knowledge Base

Structured knowledge for navigating the Federal Acquisition Regulation from an investigator's
perspective — from data anomaly to regulatory violation to legal theory. All notes are
domain-agnostic: no project names, no vendor names. For operational status → [README](../README.md).
For schema and workflow → [CLAUDE.md](../CLAUDE.md).

---

## Recommended Reading Order

Three entry points depending on your question:

**"An anomaly was detected. What FAR rule was violated?"**
→ [[coverage-map]] → relevant hook note below

**"I have a FPDS/USAspending field value. What FAR obligation does it record?"**
→ [[fpds-field-map]] → [[usaspending-field-map]] → relevant context note

**"Does my historical analysis use the correct FAR threshold for the contract year?"**
→ [[threshold-history]]

---

## Orientation

- [[coverage-map]] — **Which FAR Parts matter for oversight, and how do they map to fraud patterns and data fields.** The primary navigation dispatch table.
- [[threshold-history]] — **SAT and MPT values by FAC effective date.** Critical for applying the correct threshold when analyzing contracts from prior fiscal years.
- [[supplement-overview]] — **FAR vs. DFARS vs. agency supplements.** VA-CVE vs. SBA SDVOSB distinction; DFARS 252.219-x for DOD contracts; which supplements change detection logic.

---

## Competition Requirements (FAR Parts 5, 6, 13–15)

- [[sole-source-exceptions]] — **FAR 6.302-1 through 6.302-7: the seven statutory sole-source circumstances.** J&A obligation; FPDS `reasonNotCompeted` domain values; follow-on exception misuse.
- [[extent-competed-codes]] — **A/B/C/D/E/F/G code definitions.** C and G as primary fraud flags; de facto sole source (code A + one offer); G above SAT as data anomaly.
- [[justification-approval]] — **J&A content requirements (FAR 6.303); approval authority thresholds by dollar value.** False J&A as FCA §3729(a)(1)(B) predicate; public availability for FOIA.
- [[simplified-acquisition]] — **FAR Part 13 SAP framework; reduced competition documentation below SAT.** FAR 13.003(c) anti-splitting prohibition; F/G codes; micro-purchase tier.

---

## Contract Modifications (FAR Part 43)

- [[modification-reason-codes]] — **A–M modification reason codes in FPDS (`action_type`).** T4C (E/F) false-positive identification; Code B as scope-creep signal; USAspending amendment chain reconstruction.
- [[cardinal-change-doctrine]] — **Qualitative test for when modification scope requires re-competition.** No fixed FAR threshold; 50% delta heuristic; DOGE-era T4C context; option exercise exclusion.

---

## Small Business Programs (FAR Part 19, SBA Regulations)

- [[set-aside-programs]] — **8(a)/HUBZone/SDVOSB/WOSB eligibility criteria; FPDS set-aside type codes.** VA-CVE vs. SBA SDVOSB programs; 8(a) sole-source threshold ($4.5M/$7.5M); 2025 SBA audit.
- [[size-standards]] — **SBA NAICS-specific revenue and employee thresholds; 5-year trailing average; affiliate aggregation rule.** SBA JSON API (`api.sba.gov/naics/naics.json`); self-reported SAM fields.
- [[subcontracting-limits]] — **FAR 52.219-14: 50% self-performance rule for set-aside service contracts.** Ostensible subcontractor rule (13 CFR 121.103(h)(4)); DFARS 252.219-7003 for DOD; subaward concentration ratio.
- [[certification-obligations]] — **Recertification triggers; SAM.gov expiration fields; SBA type codes by program.** Continuous obligation vs. point-in-time; long-term contract recertification at option periods.

---

## Integrity Requirements (FAR Part 3 + Companion Statutes)

- [[fca-doctrine]] — **31 U.S.C. §§ 3729–3733: the legal framework every hook note builds toward.** Treble damages; civil penalties per claim; qui tam relator mechanics and share (15–30%); public disclosure bar; why data analytics is lead generation, not direct filing.
- [[anti-kickback-act]] — **41 U.S.C. ch. 87 / FAR 3.502: kickback prohibition; FCA parallel civil liability.** Proxy detection signals from public data; sole-source + CO concentration as relationship flag.
- [[procurement-integrity-act]] — **41 U.S.C. §2102 / FAR 3.104: post-employment 1-year bar at >$10M; source selection information prohibition.** 18 U.S.C. §207(c) senior official bar; detection limitations.

---

## Detection Hooks — Compiled Anomaly→Legal Chains

Each note contains: violation definition | data signal | detection rule | FCA chain | enforcement pattern | limitations. Self-contained — no second fetch needed.

- [[hook-order-splitting]] — **FAR 13.003(c) → threshold clustering → FCA §3729(a)(1)(A).** Same vendor + same office + N awards < SAT + sum > SAT. T4C and fiscal-year false positives.
- [[hook-sole-source-manipulation]] — **FAR 6.302 J&A → extent_competed C/G → FCA §3729(a)(1)(B).** De facto sole source (A + one offer). Urgency exception chronic misuse.
- [[hook-scope-creep]] — **FAR Part 43 / cardinal change → B-type modification inflation → FCA.** 50% delta heuristic; T4C exclusion; DOGE-era FY2025 context; R&D false positives.
- [[hook-certification-fraud]] — **FAR 52.219-14 / SBA recertification → SAM expiration vs. award date → FCA §3729(a)(1)(A).** Three detection paths: expiration, size exceedance, parent affiliation. 2025 SBA audit context.
- [[hook-passthrough]] — **FAR 52.219-14 50% rule + ostensible subcontractor rule → subaward concentration ratio → FCA.** Subaward data fields; FFATA reporting threshold limits; $750K prime floor.
- [[hook-kickback-indicators]] — **41 U.S.C. ch. 87 + PIA → CO-vendor concentration + pricing premium → FCA.** All signals are proxy only; whistleblower required for prosecution. Revolving door timing.

---

## Data Signatures — Field-to-FAR Maps

- [[fpds-field-map]] — **FPDS field names → FAR obligations they record.** Naming discrepancies between FPDS, USAspending API, and bulk CSV. Fields NOT in FPDS (require SAM.gov or other source).
- [[usaspending-field-map]] — **USAspending bulk CSV columns (Contracts_PrimeTransactions); subaward API fields.** UEI/DUNS transition (April 2022); fiscal year data availability; amendment chain reconstruction.
- [[sam-entity-field-map]] — **SAM.gov Entity API v3 fields: SBA type codes, expiration dates, corporate hierarchy, size.** Public extract `annualRevenue` limitation; FAPIIS for prior enforcement check; bulk extract vs. API strategy.

---

## Cross-References

| Area | Location |
|------|----------|
| Schema and workflow | [CLAUDE.md](../CLAUDE.md) |
| FAR currency checker | [scripts/verify-far-versions.py](../scripts/verify-far-versions.py) |
| Raw clause text (any FAR Part) | `https://www.ecfr.gov/current/title-48/chapter-1/part-N` |
| Official FAR DITA/XML source | [github.com/GSA/GSA-Acquisition-FAR](https://github.com/GSA/GSA-Acquisition-FAR) |
| ecfr-mcp (on-demand retrieval) | [github.com/1102tools/ecfr-mcp](https://github.com/1102tools/ecfr-mcp) |
| eCFR API documentation | `https://www.ecfr.gov/developers/documentation/api/v1` |
