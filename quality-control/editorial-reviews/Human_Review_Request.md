# Request for Human Expert Review (Gates 5 and 6)

**Status:** open. Gates 5 (independent challenge) and 6 (editorial approval) are met in form only. Every review so far was carried out by the same AI system that produced the research. This file is the brief and response template to send to human reviewers. When a review is received, save it under `quality-control/editorial-reviews/` and record the decisions in `Response_to_Review.md`.

## What to send

- The paper: `publications/final-edition/out/Baseline_Paper.pdf` (or `.docx` for tracked comments).
- Optional depth: the ten research reports in `research/**`, the master chronology `chronology/Master_Chronology.md`, the audit `quality-control/source-audits/M2_Audit.md`.
- The evidence workbook `database/exports/evidence_database.xlsx`, for reviewers who want to check claims.

## Reviewer profiles sought

At least two reviewers, and ideally four, with no involvement in the project:

1. A scholar of the CHT or of Bangladesh politics who reads Bangla.
2. Someone with first-hand knowledge of hill communities. A Marma, Tripura or smaller-community perspective is especially needed, because these communities are the most under-represented in the evidence.
3. Someone familiar with Bengali residents' organisations in the CHT, the most under-sourced perspective (paper §6.4).
4. A specialist on the Myanmar border and Rakhine (paper §8, §13).

**Safety note for the request.** Reviewers' identities are not recorded in the repository unless they agree. The safety rules in `RESEARCH_METHODOLOGY.md` §6 apply to any material they supply.

## Questions for reviewers

1. **Factual errors.** Is any statement of fact wrong, outdated or misdated? Please cite the section and the claim ID in brackets.
2. **Grading.** Is any claim given a stronger or weaker status than the evidence you know of supports?
3. **Missing evidence.** Which sources should change a finding? Bangla, Chakma, Marma and government documents are especially welcome, above all:
   - the 2026 clause-level government list;
   - the Operation Uttoron order;
   - the 2024 and 2025 inquiry reports;
   - Land Commission records.
4. **Balance.** Does the paper treat the government, the PCJSS, UPDF, Bengali residents' organisations and the smaller communities fairly? Is any perspective misrepresented?
5. **Interpretations (§14).** Is any significant interpretation of why the conflict continues missing or mischaracterised?
6. **Safety.** Does anything in the paper risk harm to a person or community: identification, location detail or operational detail?
7. **Verdict.** Choose one: publishable as a baseline; publishable after the revisions listed; or not publishable.

## Response template

```
Reviewer reference (anonymous code):
Relevant expertise:
Conflicts of interest:

1. Factual errors (section / claim ID / correction / source):
2. Grading disagreements:
3. Missing evidence:
4. Balance:
5. Interpretations:
6. Safety concerns:
7. Verdict:
```

## Closing the gates

Gate 5 is closed when the paper has had at least two independent human reviews and every point raised is answered in `Response_to_Review.md`. Gate 6 is closed when a reviewer's verdict is "publishable" or "publishable after revisions" and those revisions have been made and re-audited (`scripts/integrity_audit.py`).
