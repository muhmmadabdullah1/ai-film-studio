# AI Film Studio

A self-hostable foundation for planning and tracking AI-assisted short-film projects.

## Current Phase 1 features

- FastAPI backend with interactive API documentation
- SQLite persistence for film projects and scenes
- Create, list, and retrieve project records
- Dockerfile and Docker Compose development setup
- Health endpoint and a basic automated test
- Provider-neutral production pipeline stage contract

**Not implemented yet:** a web dashboard, background scheduler/job queue, AI script or media generation, rendering, YouTube publishing, and WhatsApp notifications. These are later phases, not working features in this foundation.

## Run locally

1. Install Python 3.12 or newer.
2. Create and activate a virtual environment.
3. Install dependencies: `pip install -r requirements.txt`
4. Copy `.env.example` to `.env` (optional for local defaults).
5. Start the API: `uvicorn app.main:app --reload`
6. Open `http://127.0.0.1:8000/docs`.

See [the setup guide](docs/SETUP.md) for exact commands and example requests.

## Run with Docker

Copy `.env.example` to `.env`, then run `docker compose up --build`. The API is available on port 8000.

## Safety and publishing

No video generation or automatic publishing is enabled. Future integrations must use authorized provider accounts, protect API credentials, respect copyright and platform policies, and keep human review and approval in the workflow. The initial creative direction is English-language short films for a US/UK audience; content boundaries should be checked at script and final-review stages.

## Roadmap

See [docs/ROADMAP.md](docs/ROADMAP.md).
