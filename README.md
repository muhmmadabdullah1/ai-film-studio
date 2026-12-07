# AI Film Studio

A self-hostable workspace for planning and tracking AI-assisted short-film production.

## Working features in this repository

- FastAPI backend with interactive API docs
- SQLite persistence for film projects and scenes
- Create, list, and retrieve film projects
- Add, list, and delete scenes inside a project
- Browser dashboard at `/dashboard`
- Dockerfile and Docker Compose setup
- Health endpoint and automated test workflow on GitHub Actions

## Not implemented yet

This is not yet an end-to-end AI video generator. LLM script generation, image/video generation, voice synthesis, rendering, background job queue, YouTube publishing, and WhatsApp notifications are not connected. The dashboard currently provides project and scene planning only.

## Run locally

1. Install Python 3.12 or newer.
2. Create and activate a virtual environment.
3. Install dependencies: `pip install -r requirements.txt`
4. Copy `.env.example` to `.env`.
5. Start: `uvicorn app.main:app --reload`
6. Open `http://127.0.0.1:8000/dashboard` or API docs at `http://127.0.0.1:8000/docs`.

See [docs/SETUP.md](docs/SETUP.md).

## Docker

Copy `.env.example` to `.env`, then run `docker compose up --build`. The API and dashboard are served on port 8000.

## Safety

No automatic publishing or policy bypass is included. Future provider integrations must use authorized credentials, respect copyright and platform rules, and retain human review before publication. The intended creative direction is English-language short films for US/UK viewers; review each script and final output before release.

See [docs/ROADMAP.md](docs/ROADMAP.md).
