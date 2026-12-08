# Media provider connections

The repository cannot create footage without a real provider account, API access, and a model endpoint. It includes a fal.ai queue adapter and an ElevenLabs TTS adapter; both use your own accounts and billing.

## Video generation (fal.ai)

1. Create/sign in to a fal.ai account and create an API key.
2. Select a video model in the fal.ai model catalogue. Copy its exact model endpoint/ID.
3. Set locally (never commit keys):
   - `FAL_KEY=...`
   - `FAL_VIDEO_MODEL=provider/model-endpoint`
4. Check that model's required request JSON. The adapter sends `{"prompt":"..."}` by default. If it needs fields such as duration, aspect ratio, image URL, or resolution, set `FAL_VIDEO_REQUEST_JSON` to a JSON object containing those additional fields. The adapter merges them with the prompt.
5. Optional: set `FAL_TIMEOUT_SECONDS=1800`.

Different models have different input and output schemas. Test one short shot first and verify output quality/cost before generating a full film. The adapter extracts HTTPS media URLs recursively from the completed response; unusual model responses may need a model-specific adapter.

## Voice generation (ElevenLabs)

Set:
- `ELEVENLABS_API_KEY=...`
- `ELEVENLABS_VOICE_ID=...`
- Optional `ELEVENLABS_MODEL_ID=eleven_multilingual_v2`

Use only a voice you own or are authorized to use. The included adapter saves MP3 output.

## Image generation

Image generation is not wired to a vendor in this release. Use the connected agent's image-generation capability or add a provider-specific adapter. Do not pretend that a text prompt alone creates an image file.

## Secrets

Put values in your local `.env` or Antigravity's secret manager. Never paste keys into chat, commit them, or put them in project notes. Rotate a key immediately if it is exposed.
