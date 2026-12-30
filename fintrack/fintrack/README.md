# FinTrack
![tests](https://github.com/robinkumartech-dev/fintrack/actions/workflows/tests.yml/badge.svg)

Personal income and expense tracker built with Django and Chart.js.

## Features
- Accounts with private data per user
- Add, edit and delete income and expenses by category
- Monthly summary, category and 6-month charts
- Monthly budget limits with over-budget warnings
- JSON API (`/api/summary/`, login required) and CSV export

## Run locally
```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
export DEBUG=1                  # PowerShell: $env:DEBUG="1"
python manage.py migrate
python manage.py runserver
```
Open http://127.0.0.1:8000/register/

## Tests
`python manage.py test` (with DEBUG=1)

## Deploy on Vercel
Import this repository, set `SECRET_KEY`, connect a Neon Postgres database (`DATABASE_URL`) and redeploy.
