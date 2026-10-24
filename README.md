# SAP-C02 Practice Desk

A dependency-free static study site for the 529 AWS Certified Solutions Architect Professional practice questions in `exam-banks.md`.

## Run locally

From this folder, run:

```sh
python3 -m http.server 4173
```

Then open [http://localhost:4173](http://localhost:4173). A question can be opened directly with a URL such as `http://localhost:4173/?q=3`.

## Build for static hosting

```sh
python3 tools/parse_exam.py
python3 tools/build_static.py
```

Upload the contents of `dist/` to a static origin such as S3. The site uses no server-side code or third-party JavaScript. Answer progress is stored in one browser `localStorage` session; it remains in that browser and can be cleared with **รีเซ็ต session**.

## Source data

`data/questions.json` is generated from `exam-banks.md`. The answer key and source explanations are retained. Question 271 has an answer key but the source PDF does not provide an explanation. Question 483 is missing option A in the source transcription, so its available options are retained as B–D.
