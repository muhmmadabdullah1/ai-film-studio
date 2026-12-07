# Local setup

## Windows PowerShell

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
uvicorn app.main:app --reload
```

Open the API docs at http://127.0.0.1:8000/docs and health check at http://127.0.0.1:8000/health.

## Linux / macOS

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload
```

## Quick API check

Create a project:

```bash
curl -X POST http://127.0.0.1:8000/projects \
  -H "Content-Type: application/json" \
  -d '{"title":"The Deep Signal","premise":"A strange signal rises from the ocean.","language":"English"}'
```

List projects: `GET http://127.0.0.1:8000/projects`.

## Tests

Run `pytest` from the repository root.

## Notes

- SQLite data is stored in `data/ai_film_studio.db` by default.
- Keep real API keys only in your local `.env`; never commit them.
- External generation and publishing services are not connected in Phase 1.
