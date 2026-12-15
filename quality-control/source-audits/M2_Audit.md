# Milestone 2 Audit and Gate Reassessment

**Agent:** A11 (evidence audit), with A12 (contradiction) and A13 (editorial) notes. **Date:** 2026-12-15. **Scope:** the four Milestone 2 work packages (WP-02 land and demography, WP-06 international geopolitics, WP-07 human rights, WP-08 political economy), the WP-09 master chronology, the Gate 2 actor dossiers, the closure of the open Stage 4.5 findings, and the Milestone 2 edition of the integrated paper.

**Independence caveat.** Like the Milestone 1 audit and review, this audit was carried out by the same AI system that collected the evidence and wrote the paper. It checks the work against the evidence files mechanically, but it is not the independent review a reader would assume. Human expert review is still required before any of this work is treated as reviewed.

Machine outputs: `M2_audit_output.txt` (`scripts/integrity_audit.py` on the revised paper) and `M2_accord_tracker_check_output.txt` (`scripts/check_accord_tracker.py` against the PCJSS PDF).

## 1. Evidence base after Milestone 2

| Measure | Milestone 1 | Milestone 2 |
|---|---|---|
| Research documents | 6 | 10, plus the master chronology |
| Source records | 325 | 399 |
| Distinct works (after de-duplication) | about 282 | about 349 (41 duplicate groups) |
| Records not accessed directly | 33 | 68 |
| Claims | 450 | 532 |
| Events | 129 | 155 (143 distinct after clustering duplicates across packages) |
| Actors / relationships | 63 / 24 | 78 / 72 |
| Logged reassessments (`claim_assessment_history`) | 0 | 20 |

Claims by status: verified 102, corroborated 117, reported 214, contested 45, disputed_attribution 13, unverified 41. `scripts/build_database.py --strict` reports no problems; the 25 informational notes are sources not yet cited by any claim.

## 2. Closure of the Stage 4.5 findings

| Finding | Severity | Action | Status |
|---|---|---|---|
| F-1 uniform access date on 325 records | Minor | A note on every Milestone 1 source record states that 2026-12-09 is a batch value and that true dates (5 to 12 December 2026) cannot be recovered. Milestone 2 records carry their true date. The paper says the same (§2.1). | Closed (disclosed; cannot be corrected) |
| F-2 CLM-COMM-055 statement text | Minor | The contested upazila was removed from the statement; history row logged. | Closed |
| F-3 twelve recommended regrades | Major | Ten single-work "corroborated" claims regraded to reported; CLM-BASE-005 to verified after the source was re-opened; CLM-BASE-015 to contested/low. All logged in `evidence/verification/assessment_history.json` and loaded into the database. The paper reports the new grades (§2.1, §4.2). | Closed |
| F-4 clause parse not checked against the PDF | Major | `scripts/check_accord_tracker.py` checks all 72 tracker entries against the PDF: 208 checks, 0 failures; a seeded random sample of 15 clauses also passed. One real gap was found and corrected: ACC-D-7 had no PCJSS assessment. Two apparent label mismatches (ACC-B-35, ACC-D-3) were weaknesses of the checker's verb matching, not tracker errors. | Closed |
| A-15 CLM-STATE-058 claim type | Minor | Changed from allegation to official_statement; logged. | Closed |
| A-19 grading of the "two countries" statement | Minor | All four files now grade the statement as verified as said (content unverified); logged. Paper §9.2 updated. | Closed |
| A-10 contradictory access flags (SRC-COMM-010 / SRC-HIST-021) | Minor | SRC-COMM-010 set to not accessed directly, matching SRC-HIST-021 (abstract only); note added. The one claim using it (CLM-COMM-011) keeps two other direct sources. | Closed |
| A-13 same source listed twice in a claim's evidence | Minor | Reviewed: in every case the two entries carry different excerpts from one source. The audit script already counts them as one work, so corroboration is not inflated. Kept by design (several excerpts per source are allowed); recorded in this audit. | Closed (no change needed) |
| A-17 SRC-COMM-021 record errors | Minor | Correction note added: owner A02, an Accord reprint inside SRC-BASE-001 rather than the same document, URL not opened. | Closed |
| A-18 BGB camp among the "17 new camps" | Minor | New claim CLM-STATE-077 from the PCJSS report p.49: 16 Army camps and 1 BGB camp in 2023-24; BGB camps are exempt from D.17(a). Paper §5.2 updated. | Closed |

## 3. Milestone 2 evidence checks

**Government clause list (added after the first audit pass).** The ministry's Annual Report 2021-22 (SRC-STATE-060), downloaded from mochta.gov.bd, is set in a legacy Bijoy font. Its summary paragraph was read from the extracted glyph codes; the clause numbers are Arabic numerals and sum exactly to 48, 15 and 9 (checked by `scripts/compare_government_clause_list.py`). The per-clause table did not extract legibly and was not used.

**Identifiers.** All 438 identifiers cited in the revised paper resolve (399 claims, 39 sources). Every source cited directly appears in the reference table.

**Single-work and indirect-only grading.** The audit found four Milestone 2 claims graded above what their evidence supports. All four were regraded on 2026-12-15 with history rows:

- CLM-HR-011 (Bawm returns): corroborated on one work, because SRC-HR-015, SRC-COMM-029 and SRC-MMR-040 are records of the same article. Now reported.
- CLM-CHR-004 (Ramgarh 2011): corroborated on one fetched report. Now reported, and the chronology event EVT-2011-CHR-01 is now reported too.
- CLM-HR-015 (no comparable casualty series): corroborated/high on two sources not opened directly. Now reported/medium. The finding itself, a project comparison across files, is unchanged.
- CLM-GEO-016 (US base rumours): corroborated on two search-summary sources. Now reported.

Two Milestone 1 claims still rest only on sources not accessed directly while graded verified: CLM-STATE-055 (a statement about the project's own parse of the PCJSS report, SRC-STATE-002) and CLM-BASE-065 (that the ISPR and BGB originals were *not* located). Both were accepted in Milestone 1 because they describe the project's own records rather than outside facts. They are noted again here.

**Duplicates.** 41 duplicate groups were found among the 399 records. One flagged pair, SRC-HR-009 and SRC-PE-005, is a false positive: the audit's URL normaliser drops the query string, and the two Daily Observer pages (`news.php?id=315090` and `id=448489`) are different articles.

**Status wording in the paper.** The new Sections 10 to 13 were checked by the same wording rules as Milestone 1. Seven flags in the first pass were corrected: places where the word "contested" was used loosely next to a claim graded "reported", one "documented" heading over reported claims, and two allegation sentences without attribution. The second pass shows no flags in Sections 10 to 13. In Sections 1 to 9 and 14 to 15 the flags are those reviewed and accepted in the Stage 4.5 audit, plus two new false positives: in §14 a "(reported)" label for CLM-LAND-020 is read against CLM-LAND-003 in the same sentence, and in §8.2 the word "establishing" inside a quotation is read as an evidence claim.

**Numbers.** The checks in `integrity_audit.py` (d) give the same results as at Stage 4.5. Numbers in the new sections were checked by hand against the claim statements: Land Commission applications (22,881; "more than 24,000"), returnee families (12,222; 9,780 without land), IDP range (about 82,000 to 90,000), cluster-village families (26,220 in 81 villages), Bawm detentions (142 arrested; 59 held; 3 deaths), extortion (Tk 381 crore to Tk 1,200 crore; 471 incidents), the CHT ministry allocation (Tk 1,457 crore), the border road (178 km of 317 km), tobacco (127 ha to 1,437 ha) and Rohingya voucher tiers. All match.

**Knowledge-currency rule.** Every post-mid-2026 statement in the new sections traces to a source retrieved in this session (access date 2026-12-15). Sources seen only through search summaries are marked as such and no claim resting only on them is graded above reported.

**Safety rules.** The human rights report and paper §11 name no survivor, witness or private victim; public officeholders and public leaders are named. Locations are at upazila level or above. Paper §12 states structures and allegations only and describes no method of extortion or smuggling. The actor dossiers reproduce actor descriptions from the evidence files, which name founders and leaders of public organisations only.

## 4. Contradictions found in Milestone 2 (A12)

- **Arms surrender date, February 1998.** EVT-1998-ORG-01 gives 9 February; EVT-1998-HIST-01 and CLM-HIST-066 give 10 February, with 9 February as the planned date. Unresolved in the event files; flagged in the master chronology and in paper §15.
- **Land Commission meeting, October 2025.** EVT-2025-LAND-01 (16 October) and EVT-2025-STATE-02 (19 October) date different steps: the notice of postponement and the scheduled meeting. Not a conflict; explained in the chronology.
- **Duplicate events across packages.** Twelve event records duplicate events recorded by another package (for example the Accord signing, the Regional Council Act and the 2010 High Court ruling). The chronology shows them together under the weakest status of the group; the event files are not merged.
- **House and casualty counts** for every communal-violence event added in Milestone 2 (Mahalchhari 2003, Sajek 2008, Ramgarh 2011, Taindong 2013, Longadu 2017) differ by source, often by a factor of five or more. The claims record the ranges; the paper gives no single figure.
- **Settler and hill victim counts.** Bhushanchhara (1984) rests on Bengali community sources only (unverified); hill-victim massacres rest mostly on Amnesty and hill sources. The asymmetry in documentation is recorded in CLM-HR-016 and paper §11.1.

## 5. Gate reassessment (charter §6.3)

| Gate | Milestone 1 verdict | Milestone 2 verdict | Reasoning |
|---|---|---|---|
| 1. Historical completeness | Not met | **Met at baseline level** | Every period from before 1860 to 2026 now has narrative (HIST, LAND, HR, ORG, STATE, MMR, BASE), sources and a chronology. `chronology/Master_Chronology.md` holds 143 distinct events with per-period coverage. The thinnest periods remain before 1860 (4 events) and 1998 to 2022 (33 distinct events over 25 years, up from 28 after five gap events were added). Conditions: one unresolved date conflict; no Bangla, Chakma or Marma chronology sources. |
| 2. Actor completeness | Not met | **Met at baseline level** | 64 organisations and institutions have separate generated dossiers (`research/actor-dossiers/`) with profile, relationships, claims and events. 72 relationships are recorded, each tied to a claim and source. Conditions: three actors (Kapaeeng Foundation, All India Chakma Students' Union, NHRC) have no recorded relationship, and 22 dossiers rest on fewer than three claims. Claim lists in dossiers are text matches, not curated attributions, which each dossier states. |
| 3. Institutional completeness | Partly met | **Met with conditions** | The government's own clause-level record was found and examined: the Ministry of CHT Affairs' Annual Report 2021-22 lists the status of all 72 clauses (48/15/9) [CLM-STATE-078; SRC-STATE-060]. Comparing it with the PCJSS's 2026 quotation of the government gives 34 of 44 matching, 7 higher and 3 lower [CLM-STATE-079; `evidence/verification/accord_government_2022_comparison.csv`], so the tracker's government column no longer rests on the PCJSS alone. The UNPFII statement (CLM-GEO-013) gives the headline figure a direct government source. Conditions: the 2026 clause list is unpublished; the Operation Uttoron order is an unpublished executive order (searches in English and Bangla, 2026-12-15, found no text), so it is examined only through the UN 2011 study and secondary accounts. |
| 4. Evidence completeness | Met with conditions | **Met** | All 532 claims carry status and confidence; every paper claim traces to evidence; the regrades are made and logged; the clause tracker is checked against the PDF. Remaining conditions are minor (A-10, A-13, A-17, A-18). |
| 5. Independent challenge | Met in form; independence caveat | **Met in form; independence caveat** | Contradictions are recorded (Section 4). The challenge is still not independent of the author. |
| 6. Editorial approval | Provisionally met | **Provisionally met** | The revised text passes the identifier, wording and number checks, and the exports (DOCX, HTML, PDF) were regenerated. "Provisional" because no human expert has read the paper. |

**Verdict.** The Milestone 2 work packages are complete at baseline level, and Gates 1, 2, 3 and 4 are now met with the stated conditions. All Stage 2.5 and Stage 4.5 findings are closed. Gates 5 and 6 cannot be fully met by an AI-only process. The project is complete as an AI-produced research baseline. It is not complete as a reviewed publication until human experts with knowledge of the region have read it.

## 6. Recommended next steps (beyond this project's AI-only scope)

1. Human expert review of the paper and of the four Milestone 2 reports, ideally including Bengali-resident, Marma, Tripura and smaller-community perspectives.
2. Bangla-language collection for land, human rights and political economy, where the English record is thinnest.
3. Requests for the ministry's 2026 clause-level list, the Operation Uttoron order, Land Commission records and the inquiry reports of 2024 and 2025, none of which is published.
4. Resolution of the February 1998 surrender date against a primary source.
