# Front end

Static SAP-C02 practice desk. Run locally from this directory:

```sh
python3 -m http.server 4173
```

Open http://localhost:4173. Build the static site with `python3 tools/build_static.py`.
`tools/parse_exam.py` rebuilds `data/questions.json` from the repository-level `exam-banks.md` and study notes under `data/`.
