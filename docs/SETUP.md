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


## Enable AI story outlines

The AI outline feature uses an OpenAI-compatible chat-completions endpoint. In your local `.env`, set:

```env
LLM_API_KEY=your_provider_key
LLM_BASE_URL=https://api.openai.com/v1
LLM_MODEL=gpt-4o-mini
```

Use the exact base URL and model identifier provided by your chosen compatible provider. Restart the server after changing environment values. Open a project in the dashboard and click **Generate outline**. The result is returned to the dashboard; it is not automatically saved as a screenplay yet.

Never paste a real API key into GitHub, chat messages, screenshots, or committed files. Keep it only in your local `.env`.
