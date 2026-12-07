# AI Film Studio

A self-hostable workspace for planning and tracking AI-assisted short-film production.

## Working features

- FastAPI backend with interactive API docs
- SQLite persistence for film projects and scenes
- Create, list, and retrieve projects
- Add, list, and delete scenes
- Browser dashboard at `/dashboard`
- Optional AI story-outline endpoint using an OpenAI-compatible chat-completions API
- Docker setup, health endpoint, and GitHub Actions tests

## What AI currently does

When you configure `LLM_API_KEY`, `LLM_BASE_URL`, and `LLM_MODEL` in your local `.env`, the API can request a story outline for an existing project using `POST /projects/{project_id}/generate-outline`. Without credentials it returns a clear configuration error. The generated outline is returned to the caller; it is not yet saved as a screenplay document.

## Not implemented yet

Image/video generation, voice synthesis, editing/rendering, persistent screenplay versioning, background job queue, YouTube publishing, and WhatsApp notifications are not connected. The current dashboard manages projects and scenes; the outline endpoint is available in the API docs.

## Run locally

1. Install Python 3.12 or newer.
2. Create and activate a virtual environment.
3. Install: `pip install -r requirements.txt`
4. Copy `.env.example` to `.env` and optionally add an OpenAI-compatible provider key.
5. Start: `uvicorn app.main:app --reload`
6. Dashboard: `http://127.0.0.1:8000/dashboard`; API docs: `http://127.0.0.1:8000/docs`.

See [docs/SETUP.md](docs/SETUP.md).

## Docker

Copy `.env.example` to `.env`, then run `docker compose up --build`. The API and dashboard are served on port 8000.

## Safety

No automatic publishing or policy bypass is included. Future provider integrations must use authorized credentials, respect copyright and platform rules, and retain human review before publication. The intended creative direction is English-language short films for US/UK viewers; review each script and final output before release.

See [docs/ROADMAP.md](docs/ROADMAP.md).
