"""ElevenLabs text-to-speech adapter."""
import os
from pathlib import Path
import httpx

async def synthesize(text: str, output_file: str, voice_id: str | None = None) -> str:
    key=os.getenv("ELEVENLABS_API_KEY","").strip()
    voice=voice_id or os.getenv("ELEVENLABS_VOICE_ID","").strip()
    model=os.getenv("ELEVENLABS_MODEL_ID","eleven_multilingual_v2")
    if not key or not voice:
        raise RuntimeError("Set ELEVENLABS_API_KEY and ELEVENLABS_VOICE_ID.")
    url=f"https://api.elevenlabs.io/v1/text-to-speech/{voice}"
    async with httpx.AsyncClient(timeout=180) as client:
        response=await client.post(url,headers={"xi-api-key":key,"Accept":"audio/mpeg"},
            json={"text":text,"model_id":model,"voice_settings":{"stability":0.5,"similarity_boost":0.75}})
        if response.status_code>=400: raise RuntimeError(f"ElevenLabs failed ({response.status_code}): {response.text[:1000]}")
    path=Path(output_file); path.parent.mkdir(parents=True,exist_ok=True); path.write_bytes(response.content)
    return str(path)
