# AI Film Studio

An Antigravity-ready AI film production skill with project scaffolding, a fal.ai video adapter, ElevenLabs voice generation, FFmpeg assembly, and YouTube upload support.

## Install as an Antigravity Skill

Give Antigravity this repository URL and ask it to install the skill:

`https://github.com/muhmmadabdullah1/ai-film-studio`

Skill instructions: [SKILL.md](SKILL.md). Antigravity discovery entry: [.agent/skills/ai-film-studio/SKILL.md](.agent/skills/ai-film-studio/SKILL.md).

## Included

- Production workflow for research, story bible, screenplay, shot list, prompts, continuity and production report.
- Project scaffolding and diagnostics: `python scripts/studio.py new --title "Film title" --duration 3`, `python scripts/studio.py doctor`.
- fal.ai queue adapter for configurable video models: `providers/fal_video.py`.
- ElevenLabs text-to-speech adapter: `providers/elevenlabs_tts.py`.
- FFmpeg concat render helper.
- Official YouTube Data API OAuth authorization and upload scripts. Upload visibility defaults to private.
- FastAPI project/scene dashboard and OpenAI-compatible story-outline endpoint.

## Required connections

A working full film requires provider credentials and model access. Configure fal.ai for video and ElevenLabs for voice. Image generation must be supplied by the connected agent's image tool or a separately configured image provider. YouTube upload requires Google Cloud OAuth Desktop credentials and one-time channel authorization.

Read:
- [Antigravity setup](docs/ANTIGRAVITY.md)
- [Media provider setup](docs/MEDIA_PROVIDERS.md)
- [YouTube setup](docs/YOUTUBE.md)

Do not put API keys in chat or commit them. Keep them in local `.env`/secret storage. The exact fal.ai request fields depend on the selected model; test one short shot first.

## Run the optional dashboard

Python 3.12+:
1. `pip install -r requirements.txt`
2. Copy `.env.example` to `.env` and configure the services you use.
3. `uvicorn app.main:app --reload`
4. Open `http://127.0.0.1:8000/dashboard`.

## Honest limitations

This repository does not include free video-generation credits or a bundled AI model. Generation is performed by the provider account you connect. The generic fal adapter supports queue-style models whose completed response contains HTTPS media URLs; models with unusual schemas need a model-specific adapter. Local FFmpeg assembly is CPU-based and does not require a dedicated GPU.

YouTube publishing is never silently performed: obtain user approval for the exact title, channel, and visibility. The upload script requires an explicit `--approved` flag and defaults to private.

## Tests

Run `pytest`. CI runs the test suite on pushes and pull requests.
