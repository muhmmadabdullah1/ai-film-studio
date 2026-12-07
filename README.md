# AI Film Studio

A self-hostable foundation for planning, tracking, reviewing, and preparing AI-assisted short-film production. Phase 1 provides the backend, dashboard, SQLite persistence, scheduling hooks, health checks, and tests. It does not generate or publish videos yet.

## Phase 1 scope
- FastAPI backend and a lightweight web dashboard
- SQLite database and project/job records
- Manual approval workflow and production status tracking
- Safe configuration through environment variables
- Health endpoint, scheduler scaffold, and automated tests

## Safety and publishing
No automatic publishing is enabled in this phase. Any later YouTube integration must use explicit account authorization, respect YouTube policies and copyright, and retain a human-controlled emergency stop. The project defaults to English-language productions aimed at US/UK viewers and excludes adult or kissing scenes from its content brief.

## Run locally
See `docs/SETUP.md`.
