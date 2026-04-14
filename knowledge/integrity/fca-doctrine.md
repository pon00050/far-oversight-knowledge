---
name: False Claims Act — Framework and Qui Tam Mechanics
description: 31 U.S.C. §§ 3729–3733 liability provisions; treble damages; qui tam relator mechanics and share; public disclosure bar and original source doctrine; how data analytics fits into the FCA framework.
type: context
domain: integrity
tags: [false-claims-act, qui-tam, 31-usc-3729, treble-damages, public-disclosure-bar, original-source, relator, fca-doctrine, whistleblower]
far_parts: []
far_version: "FAC-2025-06"
created: 2026-04-14
last_verified: 2026-04-14
related:
  - "[[anti-kickback-act]]"
  - "[[procurement-integrity-act]]"
  - "[[hook-order-splitting]]"
  - "[[hook-sole-source-manipulation]]"
  - "[[hook-scope-creep]]"
  - "[[hook-certification-fraud]]"
  - "[[hook-passthrough]]"
  - "[[hook-kickback-indicators]]"
---

# False Claims Act — Framework and Qui Tam Mechanics

The False Claims Act (31 U.S.C. §§ 3729–3733) is the primary federal civil enforcement
statute for fraud against the government. It is the legal theory that converts a procurement
data anomaly into a recoverable harm. Every hook note in this vault builds toward an FCA
liability theory — this note defines the framework those theories rest on.

---

## Primary Liability Provisions (31 U.S.C. § 3729)

Two subsections are most relevant to procurement fraud:

**§ 3729(a)(1)(A) — False or fraudulent claim:**
Liability attaches to any person who "knowingly presents, or causes to be presented, a false
or fraudulent claim for payment or approval" to the federal government.

*Procurement application:* Every invoice submitted under a contract obtained through fraud
is a false claim. Pass-through fraud, certification fraud, and order splitting each produce
false claims under this subsection — the vendor submitted invoices for work performed under
a contract the vendor was ineligible to hold or a competition that should have occurred.

**§ 3729(a)(1)(B) — False statement:**
Liability attaches to any person who "knowingly makes, uses, or causes to be made or used,
a false record or statement material to a false or fraudulent claim."

*Procurement application:* A falsified Justification and Approval (J&A) certifying a FAR
6.302 sole-source exception that does not apply. A false certification of small business
size or set-aside eligibility. Each is a false statement material to the resulting payments.

**§ 3729(a)(1)(C) — Conspiracy:**
Liability attaches to anyone who "conspires to commit a violation" of (A) or (B). Covers
kickback arrangements between vendors and contracting officers.

---

## Damages

**Treble damages:** A liable party pays **three times** the amount of the government's
damages — the actual loss plus two times that amount as a penalty.

**Civil penalties per claim (2024 adjustment, 28 C.F.R. § 85.5):**
$13,946 – $27,894 per false claim, independent of damages.

**Practical scale:** A $10M contract where every invoice is a false claim generates $30M
in treble damages exposure, plus per-invoice civil penalties. For set-aside fraud that runs
across multiple contract years, each option-year invoice is a separate claim.

---

## Qui Tam Provisions (31 U.S.C. § 3730(b))

The FCA's qui tam provision allows a private person (the "relator") to file suit on the
government's behalf. The government then has 60 days (typically extended) to decide whether
to intervene and take over the case.

**Relator's share:**
- Government intervenes: relator receives **15–25%** of recovery
- Government does not intervene (relator litigates alone): **25–30%** of recovery

**Filing mechanics:**
1. Relator files a complaint **under seal** in federal district court
2. Relator simultaneously provides the government with a written disclosure statement and
   all material evidence
3. Government investigates during the seal period (typically 1–5 years in complex cases)
4. Government elects to intervene or decline — relator may proceed either way

**Relator economics example:** A $10M set-aside fraud contract → $30M treble damages →
relator share of $4.5M–$7.5M (government intervention) or $7.5M–$9M (no intervention).
This structure creates strong financial incentive for whistleblowers with inside knowledge.

---

## Public Disclosure Bar (31 U.S.C. § 3730(e)(4))

A qui tam action is **barred** if it is "based upon the public disclosure" of the underlying
allegations through: (1) federal criminal, civil, or administrative hearings; (2) congressional,
government accountability office, or other federal reports, hearings, audits, or investigations;
or (3) news media.

**Original source exception:** The bar does not apply if the relator either:
1. Disclosed the information to the government **before** the public disclosure, OR
2. Has knowledge that is **independent of** and **materially adds to** the publicly disclosed
   allegations (post-2010 PPACA amendment standard)

---

## Data Analytics and the FCA

Statistical analysis of public procurement data (FPDS, USAspending, SAM.gov) faces two
independent FCA filing risks:

**Risk 1 — Public disclosure bar:** FPDS and USAspending are government databases. Whether
they constitute enumerated "public disclosure" sources under § 3730(e)(4) remains unsettled
at the appellate level. *Baylor* (5th Cir. 2019, cert. denied 2021) held that statistical
analysis of public CMS data adds nothing beyond what was already disclosed — the most adverse
precedent for pure analytics relators.

**Risk 2 — Rule 9(b) plausibility:** Statistical anomaly alone may not rule out the "obvious
alternative explanation" (vendor is simply efficient, not fraudulent). *Providence* (9th Cir.
2021) dismissed on this basis before reaching the public disclosure question.

**The viable path:** Analytics as **lead generation** — identify targets from data, then develop
independent non-public corroborating evidence (internal documents, whistleblower testimony,
delivery records) before filing. The data pattern surfaces the candidate; the non-public
evidence closes the original-source requirement.

*For analytics-to-FCA firms (the primary audience for this knowledge base):* each hook note
identifies the **Limitations** section — which signals require whistleblower dependency and
which can be established from public data alone.

---

## Clause Text Retrieval

> **31 U.S.C. § 3729 (False Claims Act):**
> `https://www.law.cornell.edu/uscode/text/31/3729`
> **31 U.S.C. § 3730 (Civil actions for false claims / qui tam):**
> `https://www.law.cornell.edu/uscode/text/31/3730`

## Related

- [[anti-kickback-act]] — parallel civil and criminal liability; FCA as the enforcement vehicle
- [[procurement-integrity-act]] — source selection violations may trigger FCA via corrupted award
- [[hook-order-splitting]] — FCA § 3729(a)(1)(A): each invoice under a split-award series
- [[hook-sole-source-manipulation]] — FCA § 3729(a)(1)(B): false J&A as the predicate statement
- [[hook-scope-creep]] — FCA § 3729(a)(1)(A) and (B): out-of-scope invoices + false Code B cert
- [[hook-certification-fraud]] — FCA § 3729(a)(1)(A): false set-aside eligibility per award
- [[hook-passthrough]] — FCA § 3729(a)(1)(A): false FAR 52.219-14 compliance certification
- [[hook-kickback-indicators]] — FCA parallel to Anti-Kickback Act; § 3729(a)(1)(C) conspiracy
