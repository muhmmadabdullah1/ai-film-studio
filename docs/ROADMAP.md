# Roadmap and implementation status

## Included
- FastAPI project/scene tracker and dashboard.
- OpenAI-compatible story-outline endpoint.
- Antigravity skill instructions at root and under .agent/skills.
- Project scaffolding and CPU-based FFmpeg concat export helper.
- fal.ai queue-based video adapter; model-specific fields can be configured.
- ElevenLabs text-to-speech adapter.
- YouTube Data API OAuth authorization and upload helper with explicit approval gate; private visibility is default.
- GitHub Actions tests.

## External requirements / remaining limitations
- Image generation uses the connected Antigravity image tool; no separate image vendor adapter is bundled.
- fal.ai models have different request schemas. Select a model and configure its required fields.
- End-to-end execution inside a live Antigravity installation has not yet been verified.
- Full production requires provider credentials/credits and FFmpeg.
- YouTube OAuth requires Google Cloud setup and one-time channel authorization.

Never claim media generation or upload succeeded without actual files/API confirmation. Obtain approval before every YouTube upload.
