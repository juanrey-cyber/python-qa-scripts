# Python QA Scripts — Log Analysis, API Validation, Reports

**EN | ES**

## What this proves / Qué demuestra

**EN:** I can write useful Python scripts with tests (pytest) — not loose snippets: read a log file and count failures, validate every record from a REST API, and generate a readable report. 3 scripts, 18 tests, all green.

**ES:** Puedo escribir scripts útiles de Python con tests (pytest) — no pedazos sueltos: leer un log y contar fallos, validar cada registro de una API REST, y generar un reporte legible. 3 scripts, 18 tests, todos en verde.

## What is inside / Contenido

| File | What it is |
|---|---|
| `scripts/log_analyzer.py` | Parses a log file: counts by level (INFO/WARNING/ERROR/DEBUG), top error messages, unknown lines |
| `scripts/api_validator.py` | Fetches users from a REST API and validates every record (id, name, email, city, company) |
| `scripts/report_generator.py` | Turns both summaries into a Markdown report |
| `data/sample.log` | Synthetic log (20 lines, marked as demo data) for practice |
| `tests/` | 18 pytest tests — no script ships without tests |
| `expected-output.md` | Real output of the test run and the CLIs (verified 26-nov-2026) |
| `guia-de-estudio.md` | Study guide in Spanish: concepts, interview questions, exercises |

## Data / Datos

- The log in `data/sample.log` is **synthetic demo data**, written for this repo.
- The API is **JSONPlaceholder** (https://jsonplaceholder.typicode.com/users), a free demo API with synthetic users, not real people. The validator's tests use a fake fetcher and need no network. / La API es de demo con usuarios sintéticos, no personas reales. Los tests usan un fetcher falso y no necesitan internet.

## How to run / Cómo correrlo

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pytest -v                    # 18 tests
python scripts/log_analyzer.py data/sample.log
python scripts/api_validator.py
```

Expected: **18 passed, 0 failed.** / Esperado: 18 pasados, 0 fallos.

## Skills covered / Skills que cubre

Python · pytest (unit tests, tmp_path, fakes) · file parsing with regex · REST API validation with requests · Markdown report generation · CLI scripts.

## Series / Serie

QA portfolio (same author):
- [`sql-practice`](https://github.com/juanrey-cyber/sql-practice) — SQL: JOINs, GROUP BY, CTEs, window functions (SQLite, verified answers)
- [`api-testing-postman`](https://github.com/juanrey-cyber/api-testing-postman) — API testing: 14 requests, 27 assertions, CRUD + error cases
- [`playwright-qa`](https://github.com/juanrey-cyber/playwright-qa) — Playwright: 1 login test, 3 assertions, Chromium

## Honest note / Nota honesta

This is practice built while learning Python for QA ("aprender mientras se aplica"): real scripts, real tests, verified by running them (18/18 green, CLIs verified against the live demo API). It does not claim production QA experience. / Esto es práctica construida mientras aprendo Python para QA: scripts reales, tests reales, comprobados corriéndolos (18/18 en verde, CLIs verificados contra la API de demo en vivo). No afirma experiencia de QA en producción.
