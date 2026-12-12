# Rewriting the per-option explanations

Joseph asked (12 Dec 2026) for every MCQ's explanations to teach: each wrong option says why it does
not answer this particular question, then what that option really is or is associated with.
Example he gave: if the question asks which translocation goes with hypercalcaemia, the t(1;19) option
should say that t(1;19) is not linked to hypercalcaemia, and what t(1;19) is actually linked to.

## Rules for each line (W: lines, one per wrong option, in bank order)
- Sentence 1: why this option does not fit THIS stem (name the stem's target).
- Sentence 2: what the option really is / is associated with, from the bank's own source
  (Lanzkowsky for onc and heme; Pizzo for the Pizzo bank). About 20 to 40 words in all.
- Numbers: give the true figure, and say what the wrong number actually describes when it is a real figure.
- No association can be stated truthfully (e.g. "Observation", "None of the above"): one plain
  sentence on why it fails.
- Newer data that contradict Lanzkowsky: say so ("Newer data: …; Lanzkowsky says …").
- The E: line (correct answer) is rewritten too when it is thin.
- A wrong key or a flawed question is fixed and listed under "Flagged" below.

## Tools
- `python3 source/tools/whydump.py source/bank/FILE.txt` prints each question with its key and current lines.
- Write a batch file (`@W key`, optional `E:`, then four `- ` lines) and apply it with
  `python3 source/tools/whyset.py source/bank BATCH.txt`. Batches are kept in `source/why/batches/`.
- Pushing changes in `source/bank/` to main rebuilds the live site (GitHub Actions).

## Status (files done)
Order: oncology (Lanzkowsky) → heme → Pizzo → zz drills.

| File | Questions | Status |
|---|---|---|
| 15_histio.txt | 25 | done |
| 15b_histio_deep.txt | 24 | done |
| 16_lpd.txt | 38 | left for the end (safety check stopped the EBV/PTLD batch) |
| 16b_lyp.txt | 5 | done |
| 17_mds_jmml.txt | 18 | done |
| 17b_mpn.txt | 25 | done |
| 18_all.txt | 195 | 120 rewritten (clin, immuno, cyto, phlike, prog, tx, tcell, infant); epi judged adequate; ds, pgx, relapse, immunotx left |
| 18b_all_deep.txt | 45 | done |
| 19_aml.txt | 150 | done |
| 19b_aml_deep.txt | 15 | done |
| 20_21_lymphoma.txt | 105 | done except 1 PTLD item (nhl-class), left with the EBV/PTLD section |
| 20b_lymph_deep.txt | 30 | done |
| 22_cns.txt | 38 | done |
| 22b_cns_deep.txt | 35 | done |
| 22c_cns_principles.txt | 11 | done |
| 23_nb.txt | 120 | done |
| 23b_nb_wt_deep.txt | 30 | done |
| 24_renal.txt | 135 | done |
| 25_rms.txt | 120 | done |
| 25b_sarcoma_rb_deep.txt | 45 | done |
| 26_bone.txt | 120 | done |
| 27_rb.txt | 105 | done |
| 28_29_gct_liver.txt | 31 | done |
| 28b_gct_deep.txt | 29 | done |
| 30_hsct.txt | 60 | done |
| 30b_hsct_deep.txt | 45 | 29 done; hsct-celltx-gene (15) and PTLD item bb0b340dc6 left for the end (safety stop) |
| 31_33_support.txt | 75 | done |
| 31b_support_deep.txt | 41 | done |
| 32b_supportive.txt | 30 | done |
| 33b_late_effects.txt | 15 | done |
| 34_psychosocial.txt | 11 | done |
| 36_amr.txt | 62 | done |
| 36b_amr_deep.txt | 60 | left for the end (safety stop) |
| 37_rdt.txt | 54 | done |
| heme/01_genomics_refvalues.txt | 14 | done |
| heme/02_systemic.txt | 36 | done |
| heme/03_anemia_approach.txt | 26 | done (6 distractors fixed) |
| heme/04_nutritional.txt | 109 | done (3 distractors fixed, 1 stem flagged) |
| heme/05_nodes_spleen.txt | 25 | done |
| heme/06_bmf.txt | 137 | done |

## Flagged for Joseph's review
- 20b_lymph_deep, hl-deep: "Which drug in OEPA/COPDAC replaced procarbazine" had two right answers (etoposide replaced procarbazine in OEPA, dacarbazine in COPDAC). Stem changed to ask about COPDAC only, so dacarbazine is the one answer. This question's saved progress resets.
- 23_nb, nb-hr: "Adding dinutuximab to induction (ANBL1531 / St Jude)" named the wrong trial; ANBL1531 tested MIBG therapy and ALK inhibitors, while St Jude NB2012 added anti-GD2 antibody to induction. Stem now names St Jude NB2012 only. This question's saved progress resets.
