# ARS Stage 6: Process Summary, Milestone 1 Integrated Baseline

**Role:** A00 (Orchestrator). **Date:** 2026-12-12. **Deliverable:** `publications/final-edition/Baseline_Paper.md` (revised after Stages 2.5, 3, 4, 3' and 4.5). **Research cut-off:** 8 December 2026.

## 1. What this run was

The project ran the Academic Research Skills (ARS) pipeline (`RESEARCH_MASTER_PLAN.md` §0) for Milestone 1. The goal was a single integrated baseline paper answering the master question:

> Why has political and armed conflict in the CHT continued for 29 years after the 1997 Accord, and how have changes across the Myanmar border since 2021 altered it, as of December 2026?

**Every agent role below was performed by an AI research agent under human direction.** There was no fieldwork, no interviews and no human expert review. The review panel in Stage 3 was simulated. The user chose FULL checkpoints after every stage. The Stage 2.5 to 4.5 checkpoints are this report and the files it lists. Stage 5 (final formats) has **not** been run.

## 2. Stages and roles

| ARS stage | Agent role | What was done | Output |
|---|---|---|---|
| Phase 1 scoping and devil's advocate checkpoint 1 | A00 | Master question, six sub-questions, FINER assessment, conditions DA1-1 to DA1-6 | `RESEARCH_MASTER_PLAN.md` |
| Stage 1 Research | A01 History; A02 Communities; A04 State and military; A03 Organisations; A06 Myanmar/Arakan; A10 December 2026 baseline | Six reports, with source, claim, event, actor and relationship files; a 72-clause Accord tracker parsed from the PCJSS's 2026 report | `research/**`, `evidence/**`, `research/military-and-government/accord_provisions.json` |
| Stage 2 Write | A13 Editorial | Integrated paper drafted from the six reports | `publications/final-edition/archive/Baseline_Paper_draft1.md` |
| Stage 2.5 Integrity | A11 Source verification | Scripted audit (`scripts/integrity_audit.py`); 9 Major and 11 Minor findings, no Critical; fixes to the paper, the HIST, COMM and BASE reports, and dated notes in 17 claims | `quality-control/source-audits/Stage2_5_Audit.md` |
| Stage 3 Review | A12, with simulated reviewers on methodology, CHT, Myanmar/region, general reader and devil's advocate | 13 Major and 19 Minor comments; decision: major revision; unresolved register U-1 to U-7 | `quality-control/contradiction-reports/Stage3_Review.md` |
| Stage 4 Revision | A13 | All 13 Major comments addressed (2 only as far as possible without new research); 18 Minor addressed and 1 partly | `publications/final-edition/Baseline_Paper.md`; `quality-control/editorial-reviews/Response_to_Review.md` |
| Stage 3' Re-review and Stage 4.5 Final integrity | A12, then A11 | All checks re-run from scratch; 2 new wording errors and an access-date misstatement fixed; gate assessment | `quality-control/source-audits/Stage4_5_Final_Audit.md`, `Stage4_5_audit_output.txt` |
| Stage 6 Process summary | A00 | This report | this file |

Intermediate versions are kept: `archive/Baseline_Paper_draft1.md` (Stage 2 as received) and `archive/Baseline_Paper_draft1_after_Stage2_5.md` (the version the panel reviewed). `Baseline_Paper_claim_map.csv` was regenerated for the revised paper: 472 section-by-identifier rows.

## 3. Evidence counts (`database/mountains.db`, rebuilt 2026-12-12 with `scripts/build_database.py`, 0 problems)

| Table | Rows |
|---|---|
| sources | 325 records (about 282 distinct works after de-duplication) |
| claims | 450 |
| evidence (claim–source links) | 737 (supports 672, contradicts 34, contextualises 31) |
| events | 129 |
| actors / aliases / relationships | 63 / 23 / 24 |
| accord_provisions | 72 |
| locations | 17 |
| reports | 6 (all at status `verification`, v0.1) |
| claim_assessment_history | **0** |
| estimates, policies, source_versions | 0 |

**Sources:**
- By layer: 1 (original documents) 36; 2 (academic) 28; 3 (institutional) 35; 4 (journalism) 223; 5 (community) 3.
- By independence: independent 183; partially independent 73; derivative 60; unknown 9.
- Accessed directly: 292; not accessed directly: 33.
- By language: English 317; Bangla 8.

**Claims:**
- By status: verified 85; corroborated 112; reported 169; contested 38; disputed_attribution 11; unverified 35.
- By confidence: high 135; medium 230; low 71; insufficient_evidence 14.
- By type: fact 239; official statement 90; allegation 51; interpretation 39; estimate 29; hypothesis 2.

| Report (agent) | Sources | Claims | verified | corroborated | reported | contested | disp. attr. | unverified |
|---|---|---|---|---|---|---|---|---|
| HIST (A01) | 47 | 81 | 7 | 28 | 24 | 16 | 4 | 2 |
| COMM (A02) | 58 | 63 | 16 | 19 | 19 | 6 | 0 | 3 |
| STATE (A04) | 59 | 76 | 30 | 19 | 23 | 2 | 0 | 2 |
| ORG (A03) | 58 | 86 | 15 | 16 | 28 | 10 | 3 | 14 |
| MMR (A06) | 51 | 78 | 9 | 18 | 44 | 1 | 3 | 3 |
| BASE (A10) | 52 | 66 | 8 | 12 | 31 | 3 | 1 | 11 |

The integrated paper cites 326 of the 450 claims and 39 sources directly.

## 4. What the quality-control stages changed

- **Errors corrected:**
  - The HIST report's in-text claim references were systematically wrong: 32 references on 23 lines, corrected.
  - The COMM report stated the contested Hatichhara upazila as fact; corrected.
  - The paper said the origin of the PCJSS part-level figures was unknown. It is SRC-ORG-002, re-opened and confirmed.
  - The paper overstated the attribution of the 25/18/29 figure in one direction. It is now recorded as contested, with three reports on one side and one on the other.
  - The paper said "325 sources". These are records; there are about 282 distinct works.
  - The paper said "documented" where the evidence was a single partial count, and generalised from one Mro land dispute.
  - The paper gave access dates of "5–12 December". All records carry one batch date.
- **Balance and transparency added:**
  - A definition of "continued", stating that no comparable violence series exists.
  - A uniform evidence/causation test for all ten interpretations.
  - Disclosure that the government's clause positions are known only through the PCJSS.
  - The definitional-gap explanation labelled as an interpretation, with a rival reading.
  - Stated gaps on non-hill victims of the insurgency and on Marma and Tripura voices.
  - A narrower, explicit location rule, with one operational detail removed.
  - Disclosure that the paper was produced by AI agents.
- **Not changed (by rule):** no claim's status, confidence or statement was overwritten. Seventeen claims received dated A11 notes. Twelve regradings are recommended to their owners (A02, A03, A04, A10).

## 5. Limitations (honest account)

1. **No independent review.** The writer, auditor and reviewers were all the same AI system in different roles. The checks are good at internal consistency (identifiers, numbers, dates, labels) and weak at catching what the evidence base itself lacks.
2. **Most of the audit did not re-verify sources.** Apart from one re-opened PCJSS statement, the audit tested the paper against the evidence files, not the evidence files against the world. The 33 sources not accessed directly were not re-checked.
3. **The core quantitative comparison is one-sided and unchecked.** The 72-clause comparison is built from the PCJSS's report, including its quotation of the government. The parse was not sample-checked against the PDF.
4. **Grading debt:**
   - Ten claims are graded "corroborated" on one work.
   - CLM-BASE-005 and CLM-BASE-015 need regrading.
   - `claim_assessment_history` is empty because no owner has yet acted.
   - Fifteen claims list a source twice.
   - Every source record carries the same access date.
5. **Language and perspective gaps:**
   - 8 of 325 records are in Bangla; none are in Chakma, Marma, Mizo or Burmese.
   - Bengali residents' organisations, the Marma and Tripura, the smaller communities other than the Bawm, women's organisations, UPDF, the Army beyond ISPR, and Rohingya civilians are thinly represented or absent.
   - The evidence base holds no records of settler or other non-hill victims of the insurgency.
6. **Recency.** The December 2026 case was four days old at the cut-off. The hostage situation was unresolved, and early accounts conflict.
7. **No measurement of trends.** The paper cannot say whether violence has risen or fallen, including after the Myanmar border changed hands.

## 6. Completion gates (charter §6.3) — Milestone 1 verdict, superseded by §8

Gates 4, 5 and 6 are met at baseline level, with conditions. Gate 3 is partly met. **Gates 1 and 2 are not met.** Details are in `quality-control/source-audits/Stage4_5_Final_Audit.md` Part 3. The project is not complete; the Milestone 1 integrated baseline has passed its audit with conditions.

## 7. Pending and out-of-scope packages — as of Milestone 1; all closed or carried forward in §8

| Package / task | Agent | Status | Why it matters for the gates |
|---|---|---|---|
| WP-02 / T-LAND: land, demography and displacement | A05 | pending (out of scope, M1) | Gate 1 (post-1997 history); the land dispute underlying interpretations 1 and 4 |
| WP-06 / T-GEO: India, China and border relations | A07 | pending (out of scope, M1) | Gate 2 (international actors); context for interpretation 9 |
| WP-07 / T-HR: human rights and civilian impact | A08 | pending (out of scope, M1) | Gate 1; the missing non-hill victims record; Bawm detention data |
| WP-08 / T-PE: political economy | A09 | pending (out of scope, M1) | Gate 2; extortion claims (interpretation 6), which are now all unverified |
| WP-09 / T-CHRONO: master chronology integration | A10 | pending | Gate 1 |
| T-ACCORD: Accord tracker | A04 | drafting | Sample-check the parse against the PDF (F-4); obtain the government's clause document |
| T-M1-AUDIT / T-M1-CONTRA | A11 / A12 | done in this run; task register not yet updated | The register in `database/seeds/tasks.json` still shows `pending` |
| Stage 5 Finalise (DOCX/PDF) | A13 | not started | Awaits the user's checkpoint on this run |

**Follow-up actions arising from this run:**
- **A02:** revise CLM-COMM-055's statement; collect Marma, Tripura and smaller-community positions; regrade COMM single-source claims.
- **A03:** regrade CLM-ORG-006, -039, -084; collect UPDF statements.
- **A04:** sample-check the tracker; regrade CLM-STATE-035; correct the claim type of CLM-STATE-058; record the BGB-camp detail of the "17 new camps".
- **A10:** regrade CLM-BASE-005 and -015.
- **A00:** fix the batch access dates; update the task register; arrange human expert review before Stage 5 output is presented as more than a baseline.

## 8. Milestone 2 (2026-12-15)

**What was done.** The five packages left out of Milestone 1 and the open audit findings were completed in one run, on branch `milestone-2`.

| Package / task | Output | Evidence added |
|---|---|---|
| WP-02 / T-LAND (A05) | `research/land-and-demography/Land_Demography_and_Displacement.md` | 16 sources, 24 claims, 6 events |
| WP-06 / T-GEO (A07) | `research/international/International_Geopolitics.md` | 20 sources, 18 claims, 7 events, 15 actors |
| WP-07 / T-HR (A08) | `research/human-rights/Human_Rights_and_Civilian_Impact.md` | 19 sources, 16 claims, 6 events |
| WP-08 / T-PE (A09) | `research/political-economy/Political_Economy_and_Development.md` | 11 sources, 12 claims, 2 events |
| WP-09 / T-CHRONO (A10) | `chronology/Master_Chronology.md` (`scripts/build_master_chronology.py`) | 7 sources, 9 claims, 5 post-1997 gap events |
| Gate 2 actor dossiers | `research/actor-dossiers/` (64 dossiers; `scripts/build_actor_dossiers.py`) | 48 new relationships (72 in all) |
| F-1 to F-4, A-15, A-19 | regrades and notes in the evidence files; `scripts/check_accord_tracker.py` | 20 rows in `evidence/verification/assessment_history.json` |
| Synthesis | Milestone 2 edition of `publications/final-edition/Baseline_Paper.md` (new §10–13; Milestone 1 edition archived) | claim map regenerated (`scripts/build_claim_map.py`) |
| Audit and export | `quality-control/source-audits/M2_Audit.md`; DOCX, HTML, PDF and XLSX regenerated | — |

**Counts after Milestone 2.** 399 source records (about 349 distinct works; 68 not accessed directly), 532 claims (verified 102, corroborated 117, reported 214, contested 45, disputed_attribution 13, unverified 41), 155 event records (143 distinct), 78 actors, 72 relationships. `build_database.py --strict`: 0 problems.

**Gates.** Gates 1 to 4 met with conditions (Gate 3 after the ministry's 2021-22 clause list was found); Gates 5 and 6 met in form only. All Stage 2.5 and 4.5 findings closed. Details: `M2_Audit.md` §5.

**Limitations added by Milestone 2.** Nearly half of the Milestone 2 source records (35 of 74) were seen only through search-tool summaries, because many Bangladeshi news and NGO sites refused automated access; no claim resting only on them is graded above reported. One Bangla source was added (the ministry's 2021-22 annual report); no other Bangla sources were added. The actor dossiers' claim lists are text matches. Human expert review remains outstanding, and it is the main remaining step; the brief and response template are in `quality-control/editorial-reviews/Human_Review_Request.md`.

