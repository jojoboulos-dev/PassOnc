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
| heme/07_hemolytic.txt | 85 | done (1 answer text corrected) |
| heme/08_extracorp.txt | 30 | done |
| heme/09a_scd.txt | 129 | done |
| heme/09b_thal.txt | 62 | done |
| heme/10_polycythaemia.txt | 30 | done |
| heme/11_wbc.txt | 34 | done |
| heme/11b_wbc_other.txt | 36 | done (1 distractor fixed) |
| heme/12_platelets.txt | 85 | done |
| heme/12b_vascular_purpura.txt | 15 | done |
| heme/13_coag.txt | 82 | done |
| heme/13b_coag_extra.txt | 18 | done |
| heme/14_vascular.txt | 40 | done (2 duplicate pairs noted) |
| heme/35_transfusion.txt | 38 | done |
| pizzo/h02_22_pred_glioma.txt | 25 | done |
| pizzo/h16_all.txt | 17 | done |
| pizzo/h17_aml.txt | 10 | done |
| pizzo/h18_19_lymph.txt | 11 | done |
| pizzo/h21_29_histio_gct.txt | 12 | done |
| pizzo/h23_nb.txt | 11 | done |
| pizzo/h24_wt.txt | 12 | done |
| pizzo/h25_27_sarc.txt | 18 | done |
| pizzo/h28_22_os_cns.txt | 13 | done |
| pizzo/h32_rb.txt | 16 | done |
| pizzo/h45_36_late_inf.txt | 12 | done |
| pizzo/h_more1.txt | 21 | done |
| pizzo/h_more2.txt | 24 | done |
| pizzo/h_more3.txt | 16 | done |
| pizzo/h_more4.txt | 12 | done |
| pizzo/h_more5.txt | 9 | done |
| pizzo/h_more6.txt | 50 | done |
| pizzo/hz01_15_basics.txt | 31 | done |
| pizzo/hz05_09_diag.txt | 22 | done |
| pizzo/hz10_14 to hz38_53, p2_*, p3_* | 165 | done |

| zz_coldrills.txt | 140 | done (each wrong option now names what it really matches, from the Collections table; tool source/tools/coldrill_why.py) |
| zz_essaydrills.txt | 241 | done (each wrong option names the essay it really belongs to, looked up in the Written-mode outlines; about 220 old lines had named the wrong essay; tool source/tools/essaydrill_why.py) |
| zz_examgaps.txt | 30 | done |

## Status: complete
Every question in every bank file now carries a per-option explanation written to
the rules above. Last sweep 12 Dec 2026: the remaining old-style items in
pizzo/h_more1-6, h18_19_lymph, h24_wt, h32_rb, h28_22_os_cns, h45_36_late_inf and
the 18_all epidemiology block were rewritten (batches pz_more.txt, pz_more2.txt,
all_epi.txt). `python3 tools/build.py bank /tmp/check.json` reports 3888 questions,
errs [].

## Flagged items — all resolved 12 Dec 2026
Joseph asked for these to be edited rather than left flagged. What changed:
- zz_coldrills coldrill-srbct: the "LEMON-W" question (answer "Memory trick") deleted; the mnemonic is still in the Collections text.
- heme/14_vascular: the two near-duplicate pairs reduced to one question each — the EHE fusion question kept in its singular form (its explanation names both WWTR1-CAMTA1 and YAP1-TFE3), and one KMP triad question kept.
- heme/04 (was 4b962f7254): stem no longer lists diabetes insipidus and optic atrophy, so it describes TRMA (Rogers, SLC19A2) rather than Wolfram; the explanation now contrasts the two. Key changes, so this question's saved progress resets.
- heme/06_bmf (was ffc690fe3b): stem now asks about the porphyrias with cytosolic defects specifically, and the keyed answer states that sideroblastic anaemia comes from the mitochondrial steps. The explanation notes that CPOX, PPOX and ferrochelatase are mitochondrial yet still do not give ring sideroblasts. Key changes, so progress resets.
- pizzo/h_more1 8f0e7e0da3: stem now attributes the 40% figure to Pizzo, so the newer chronic neutrophilic leukaemia data no longer makes the keyed answer ambiguous. Key changes, so progress resets.

## Original flag list (for reference)
- zz_essaydrills, pineal region and intracranial germ cell essays: two distractors were valid key points for the stem (an NGGCT treatment point under the pineal essay, and a pineal-tumour treatment point under the germ cell essay). Both replaced with choroid plexus key points.
- zz_coldrills, coldrill-srbct 88db81567b: the "LEMON-W" mnemonic is set as a question whose answer is "Memory trick", and "Memory trick" also appears as a distractor in other SRBCT drills. Left as written; consider dropping the mnemonic from the drill.
- 20b_lymph_deep, hl-deep: "Which drug in OEPA/COPDAC replaced procarbazine" had two right answers (etoposide replaced procarbazine in OEPA, dacarbazine in COPDAC). Stem changed to ask about COPDAC only, so dacarbazine is the one answer. This question's saved progress resets.
- 23_nb, nb-hr: "Adding dinutuximab to induction (ANBL1531 / St Jude)" named the wrong trial; ANBL1531 tested MIBG therapy and ALK inhibitors, while St Jude NB2012 added anti-GD2 antibody to induction. Stem now names St Jude NB2012 only. This question's saved progress resets.
- heme/03_anemia_approach: 6 mismatched distractors replaced (RDW 25-30%; unstable Hb -> electrophoresis alone; chronic loss -> delayed cord clamping; iron duration -> stop at normal Hb; MCA-PSV -> fetal heart rate monitoring; phototherapy -> replaces exchange)
- heme/04: 2 mismatched distractors replaced (gastric acid -> binds iron into insoluble complexes; toddler oedema -> congenital nephrotic syndrome)
- heme/04: congenital IF deficiency distractor 'Megaloblastic anaemia' was a second true answer; replaced with 'Anti-intrinsic factor antibodies are present'
- heme/04 4b962f7254: stem lists DIDMOAD (Wolfram, WFS1) features but keys thiamine; thiamine-responsive anaemia is TRMA (SLC19A2). Left as written; explanation names TRMA and notes the overlap
- heme/06_bmf ffc690fe3b: porphyria stem says all porphyria defects are cytoplasmic; CPOX, PPOX and FECH are mitochondrial. Left as written; explanation adds a note.
- heme/07_hemolytic 1327e4ecd0: keyed answer read M:E 'from 1:5 toward 1:1' (reversed); corrected to 'from 5:1 toward 1:1'. Key unchanged.
- heme/11b_wbc_other a828909360: two distractors were both splenectomy ('Splenectomy' and 'Prophylactic splenectomy'); the second replaced with 'Lifelong penicillin prophylaxis'. Key unchanged.
- heme/14_vascular: two pairs of near-identical questions (4f0eda9637 and 95d54877c4 on EHE fusions; 2ddbc9dc7f and a818119b99 on the KMP triad). Left as written; consider deleting one of each.
- pizzo/h_more1 8f0e7e0da3: Pizzo says CSF3R mutations occur in about 40% of atypical CML; later series find CSF3R mainly in chronic neutrophilic leukaemia. Pizzo's answer kept; the explanation notes the newer data.
