# Research Master Plan

Maintained by Agent 00 (orchestrator). Version 0.3, 2026-12-15 (Milestone 2 register update; version 0.2 of 2026-12-07 is in git history). Charter: [`PROJECT_CHARTER.md`](PROJECT_CHARTER.md). Rules: [`RESEARCH_METHODOLOGY.md`](RESEARCH_METHODOLOGY.md). Task register: `database/seeds/tasks.json` (loaded into `tasks` by `scripts/build_database.py`).

## 0. How this plan maps onto the ARS pipeline

The user chose to run the Academic Research Skills (ARS) pipeline as follows (decision of 2026-12-07):

| ARS stage | Project work |
|---|---|
| Stage 1 RESEARCH (deep-research, full mode) | Research for all six Milestone 1 documents: five foundation reports plus the December 2026 baseline. Each gets a report in `research/`, a sources file and a claims file in `evidence/`. |
| Stage 2 WRITE | One integrated paper drawing on the six documents: `publications/final-edition/` draft. |
| Stage 2.5 INTEGRITY | Source and claim audit (Agent 11 role), written to `quality-control/source-audits/`. |
| Stage 3 REVIEW | Simulated five-reviewer panel, including devil's advocate (Agent 12 role), written to `quality-control/contradiction-reports/` and `quality-control/editorial-reviews/`. |
| Stages 4, 3', 4' | Revision and re-review of the integrated paper. |
| Stage 4.5 FINAL INTEGRITY | Re-audit from scratch. |
| Stage 5 FINALIZE | Markdown, DOCX and PDF of the integrated paper. |
| Stage 6 PROCESS SUMMARY | Process record in `quality-control/completion-reports/`. |

Checkpoints: FULL after every stage (user's choice).

## 1. Research question brief (Phase 1 scoping)

### 1.1 Master question

**Why has political and armed conflict in the Chittagong Hill Tracts (CHT) continued for 29 years after the 1997 Accord, and how have changes across the Myanmar border since 2021 altered it, as of December 2026?**

This combines charter questions 3 (why conflict continues) and 5 (regional significance), and rests on questions 1, 2 and 4 (origins, actors, the state). It is a baseline question: it asks for an evidence-graded description of the present and how it came about. It does not ask for a forecast or a policy recommendation.

### 1.2 Sub-questions and the document that answers each

| # | Sub-question | Document | Agent |
|---|---|---|---|
| SQ1 | How did the region's legal and political status change from the 1860 annexation to 1997, and which of those changes do historians link to the outbreak of armed conflict? | `research/historical/CHT_Historical_Foundation.md` | A01 |
| SQ2 | Who are the CHT's communities, how are they counted, and through which customary and elected institutions are they represented? | `research/ethnic-communities/Indigenous_Communities_and_Governance.md` | A02 |
| SQ3 | What legal authority and documented role do the Army, BGB, police, the CHT ministry, the Regional Council and Hill District Councils have, and how has the 1997 Accord been implemented clause by clause? | `research/military-and-government/Bangladesh_State_and_Military_Institutional_History.md` + `accord_provisions.json` | A04 |
| SQ4 | Which political and armed organisations operate in the CHT, how did they emerge and split, and what is documented (as opposed to alleged) about their conduct and relationships? | `research/political-organisations/Political_Organisations_and_Armed_Movements.md` | A03 |
| SQ5 | How has the Arakan Army's expansion in Rakhine and southern Chin State since 2021, and the Rohingya crisis, changed the border Bangladesh faces? | `research/myanmar-and-arakan/Myanmar_Arakan_and_Eastern_Borderlands.md` | A06 |
| SQ6 | What do primary and independent sources establish about (a) the December 2026 implementation dispute and (b) the 3 December 2026 Hatichhara Para incident? | `research/case-studies/December_2026_Baseline.md` | A10 |

### 1.3 Scope

In scope: Rangamati, Khagrachhari and Bandarban districts; adjacent border areas of Cox's Bazar and Chattogram where they bear on CHT conflict; Rakhine and southern Chin State, Mizoram and Tripura where there is a documented cross-border link. Period: 1860 to 7 December 2026.

Out of scope for Milestone 1 (assigned later): full human rights archive (A08), political economy (A09), India and China (A07, except where needed for SQ5), land and demography in depth (A05, except figures needed for SQ2 and SQ3). These remain `pending` in the task register.

### 1.4 FINER assessment

| Criterion | Assessment |
|---|---|
| Feasible | Yes for a baseline. Primary texts (1900 Regulation, Accord, Acts) and a strong academic literature exist. Contemporary events depend on press and official statements, with no field access. |
| Interesting | High public relevance: renewed violence in December 2026, a new government reassessing the Accord, and an armed non-state authority across the border. |
| Novel | The clause-by-clause comparison of competing implementation claims (72 clauses) is not, as far as this project has found, available elsewhere in public form. |
| Ethical | Sensitive. Safety rules in methodology §6 apply: no operational detail, no identification of vulnerable people, district or upazila level only. |
| Relevant | Directly answers charter questions 1 to 5 at baseline depth. |

## 2. Methodology blueprint

- **Paradigm:** pragmatist and evidence-grading. The aim is to establish what can be supported and to what degree, not to test a single theory.
- **Design:** qualitative documentary research with structured claim extraction. Comparative process tracing for SQ1 and SQ4 (only where sources support a causal sequence). Document-level comparison for SQ3 (government against PCJSS against independent assessments of each clause).
- **Data:** secondary and documentary only. Five source layers as in methodology §2. No interviews in Milestone 1; Layer 5 material appears only where already published.
- **Unit of analysis:** the claim. Every substantive statement in a report is a row in `evidence/claims/*.claims.json` with verification status and confidence held separately.
- **Independence test:** reports that repeat one press release (ISPR, BGB, police, an organisation's statement) count as one source plus derivative copies.
- **Languages:** English and Bangla in Milestone 1. Burmese, Chakma, Marma and Mizo sources are recorded as gaps.
- **Validity safeguards:** (1) separate "what happened / what actors say / what evidence establishes / what is unknown"; (2) never promote an allegation through repetition; (3) mark every source `accessed_directly` true or false; (4) dated notes, never silent overwrites.
- **Knowledge-currency rule (added for this run):** the research assistant's background knowledge ends in mid-2026. Any statement about events after that date must come from a source retrieved in this project, never from memory.

## 3. Devil's advocate checkpoint 1 (scoping)

| # | Challenge | Severity | Response |
|---|---|---|---|
| DA1-1 | The master question invites a causal story ("why has conflict continued") that documentary sources may not support. | Major | Findings will present causes as attributed interpretations with named proponents, and reserve "the evidence establishes" for documented sequences only. |
| DA1-2 | The Accord comparison rests on a PCJSS document that is also the source of the government's clause-level position (quoted by PCJSS). This is one-sided sourcing. | Major | Government position must also be taken from government sources directly (Ministry of CHT Affairs statements, BSS reporting of the April 2026 UNPFII statement). Clause-level government text not seen directly is labelled "as quoted by PCJSS". |
| DA1-3 | Perspectives of Bengali residents of the CHT (including settler organisations) and of non-Chakma communities, especially Bawm and Mro, risk under-representation. | Major | SQ2 and SQ4 must record these organisations' published positions and the Bawm community's experience of the 2023-24 security operations, from published sources. |
| DA1-4 | The Hatichhara incident is four days old. Early reports conflict on location, unit, numbers and attribution. | Major | The case file records each account separately with time stamps and makes no finding on responsibility beyond what is documented. |
| DA1-5 | Allegations of foreign backing (e.g. the Home Minister's "two countries" remark) can enter the narrative as fact. | Critical if mishandled | Recorded only as `official_statement` with content `unverified` unless documentary evidence appears. |
| DA1-6 | Single-paper scope (integrated paper) is broad. | Minor | The integrated paper will be framed as a baseline report and point to the six documents for depth. |

**Verdict: PASS with conditions DA1-1 to DA1-5.**

## 4. Work package register and dependencies

| ID | Work package | Lead | Depends on | Status (2026-12-15) |
|---|---|---|---|---|
| WP-00 | Research infrastructure | A00, A11 | none | integrated |
| WP-01 | Geographic and historical foundations | A01, A02 | WP-00 | integrated (Milestone 1) |
| WP-02 | Land and demographic history | A05 | WP-01 | integrated (Milestone 2) |
| WP-03 | Political and armed organisations | A03 | WP-01 | integrated (Milestone 1) |
| WP-04 | State and military institutions | A04 | WP-01, WP-02 | integrated (Milestone 1); Accord tracker checked against the PDF |
| WP-05 | Myanmar and regional actors | A06 | WP-01, WP-03 | integrated (Milestone 1) |
| WP-06 | International geopolitics | A07 | WP-05 | integrated (Milestone 2) |
| WP-07 | Human rights and civilian impact | A08 | WP-01 to WP-06 | integrated (Milestone 2) |
| WP-08 | Political economy | A09 | WP-02 to WP-06 | integrated (Milestone 2) |
| WP-09 | Conflict chronology | A10 | all substantive packages | integrated (`chronology/Master_Chronology.md`) |
| WP-10 | Evidence audit | A11 | WP-01 to WP-09 | integrated (Stage 2.5, Stage 4.5, Milestone 2 audit) |
| WP-11 | Contradiction analysis | A12 | WP-10 | integrated (Stage 3 register; Milestone 2 audit §4) |
| WP-12 | Synthesis | A00, A13 | WP-11 | integrated (Milestone 2 edition of the paper) |
| WP-13 | Publication | A13 | WP-12 | verification: exported; awaiting human expert review |

```mermaid
flowchart TD
  P0[WP-00 Infrastructure] --> P1[WP-01 History and communities]
  P1 --> P2[WP-02 Land and demography]
  P1 --> P3[WP-03 Organisations]
  P1 --> P4[WP-04 State and military]
  P2 --> P4
  P1 --> P5[WP-05 Myanmar and Arakan]
  P3 --> P5
  P5 --> P6[WP-06 International]
  P4 --> P7[WP-07 Human rights]
  P6 --> P7
  P6 --> P8[WP-08 Political economy]
  P7 --> P9[WP-09 Chronology]
  P8 --> P9
  P9 --> P10[WP-10 Evidence audit]
  P10 --> P11[WP-11 Contradiction analysis]
  P11 --> P12[WP-12 Synthesis]
  P12 --> P13[WP-13 Publication]
```

Note on the task register: the seed file listed the Milestone 1 tasks as `verification` before any document existed. They are reset to `researching` in this version; a document moves to `verification` only when its report and evidence files exist.

## 5. Completion gates (charter §6.3)

Gate status is recorded in `quality-control/completion-reports/` and `quality-control/source-audits/M2_Audit.md`. As of 2026-12-15, Gates 1, 2 and 4 are met with conditions, Gate 3 is partly met, and Gates 5 and 6 are met in form only, pending human review.
