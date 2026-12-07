# Roadmap

## Phase 1 — Foundation (implemented)
- FastAPI service and interactive API documentation
- SQLite persistence for projects and scenes
- Browser dashboard for project overview
- Scene create/list/delete API
- Docker development setup
- Health endpoint and GitHub Actions test workflow

## Phase 2 — Creative workflow
- Story brief and screenplay drafting with a selectable LLM provider
- Scene breakdown, shot list, and storyboard prompt generation
- Editable scene timeline and asset tracking
- Human approval gates and revision history

## Phase 3 — Media generation
- Configurable image/video and voice providers
- Background jobs, retries, progress tracking, and cost limits
- Asset storage and render/export orchestration

## Phase 4 — Publishing
- Optional YouTube OAuth publishing
- Optional WhatsApp notifications
- Upload checklist, rights review, and human approval

External integrations must never claim completion until the provider confirms success. Secrets stay in environment variables. Publishing remains disabled until explicit authorization and credentials are configured. No policy-evasion features are planned.
