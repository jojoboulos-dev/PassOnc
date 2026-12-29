# PassOnc

A pediatric oncology MCQ web app organized into small topics (for example, *Genetics of retinoblastoma*, *Ph-like ALL* or *Medulloblastoma molecular subgroups*).

- **Easy level:** built from *Lanzkowsky's Manual of Pediatric Hematology and Oncology*, 7th ed.
- **Hard level:** built from *Pizzo & Poplack's Pediatric Oncology*, 8th ed. (2020). It covers molecular, trial and mechanistic detail that Lanzkowsky doesn't.
- **Questions mode:** 5-option MCQs. A wrong answer shows the explanation and a quick review of the topic.
- **Study mode:** shows the topic summary, then each question with a "Show answer" button.
- **Mistakes and Quick 20:** redo the questions you got wrong, or take a random mix.
- **Compete:** race friends on the same 20 MCQs with a live scoreboard (see `source/multiplayer/`).
- **Masters Series:** recorded expert lectures with video, transcript, slides and 5 quick MCQs per subtopic (see `source/bank/masters/README.md`).
- Progress is saved in the browser (localStorage). There is no login.

It is a single static file (`index.html`), so it works on GitHub Pages as is.

## Deploy on GitHub Pages

1. Create a new repository on GitHub, e.g. `passonc`.
2. Upload `index.html`, `.nojekyll` and this `README.md` to the repository root. You can drag and drop them on the GitHub website, or run:
   ```bash
   git init && git add . && git commit -m "PassOnc"
   git branch -M main
   git remote add origin https://github.com/<your-username>/passonc.git
   git push -u origin main
   ```
3. In the repository, go to **Settings → Pages → Build and deployment**, set Source to *Deploy from a branch*, choose Branch `main` and folder `/ (root)`, then click Save.
4. After about a minute the app is live at `https://<your-username>.github.io/passonc/`.

## Adding or editing questions

The questions are kept as plain-text files in `source/bank/`, in this format:

```
@T topic-id | Group (disease) | Small topic title | easy|hard | Source
R: Quick-review paragraph shown after a wrong answer and at the start of Study mode.
Q: Question stem
* Correct option (the app shuffles the order)
- Distractor
- Distractor
- Distractor
- Distractor
E: Explanation
```

To rebuild `index.html` after editing:

```bash
python3 source/tools/build.py source/bank source/data.json
python3 - <<'EOF'
d=open('source/data.json').read().replace('</','<\\/')
t=open('source/template.html').read().replace('__DATA__',d)
open('index.html','w').write(t)
EOF
```

`build.py` reports any question that doesn't have exactly 5 options and one correct answer.

## Disclaimer

PassOnc is a study aid, not a clinical reference. All questions and summaries are paraphrased from the source textbooks for self-assessment. Check doses and protocols against current trial documents and your institution's guidance.


## Hematology section

A separate hematology bank (Heme switch in the header) is built from Lanzkowsky's hematology chapters. Its bank files live in `source/bank/heme/`; files directly in `source/bank/` are oncology. Progress is stored per question using a stable hash of topic and stem, so adding questions never scrambles saved progress. `data_v1.json` is kept only to migrate progress saved by the first version of the app.
