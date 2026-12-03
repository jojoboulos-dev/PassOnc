# Editing PassOnc questions on GitHub

Edit any `.txt` file in this folder on github.com (pencil icon) and commit. GitHub then rebuilds the site in about 2 minutes, and the Android app downloads the new content the next time it opens.

- `*.txt` here = Oncology (Lanzkowsky) · `heme/` = Hematology · `pizzo/` = Pizzo · `written/` = essays · `figs/` = diagrams

## A topic
```
@T all-epi | Acute lymphoblastic leukemia | Epidemiology and predisposition to ALL | easy | Lanzkowsky ch. 16
R: One-paragraph review shown in study mode and after a wrong answer.
N: Optional extra note line (as many as you like).
```

## A question (add it under its topic)
```
Q: Question stem?
* The correct answer (exactly one line starting with *)
- Wrong option
- Wrong option
- Wrong option
- Wrong option
E: Explanation shown after answering.
```
Every question needs **exactly 5 options**. If one doesn't, the build stops and the error lists it (Actions tab).
Changing a question's stem resets students' review history for that card; fixing options or explanations does not.
