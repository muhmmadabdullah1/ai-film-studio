"""Generic fal.ai queue adapter. Model input fields are provider/model specific."""
from __future__ import annotations
import asyncio, json, os, time
from pathlib import Path
from urllib.parse import urlparse
import httpx

class ProviderError(RuntimeError): pass

async def generate_video(prompt: str, output_dir: str, request_overrides: dict | None = None) -> list[str]:
    key=os.getenv("FAL_KEY","").strip()
    model=os.getenv("FAL_VIDEO_MODEL","").strip()
    if not key or not model:
        raise ProviderError("Set FAL_KEY and FAL_VIDEO_MODEL. Choose a fal.ai video model and check its required input schema.")
    payload={"prompt":prompt}
    extra=os.getenv("FAL_VIDEO_REQUEST_JSON","").strip()
    if extra:
        try: payload.update(json.loads(extra))
        except json.JSONDecodeError as exc: raise ProviderError("FAL_VIDEO_REQUEST_JSON must be valid JSON.") from exc
    if request_overrides: payload.update(request_overrides)
    headers={"Authorization":f"Key {key}","Content-Type":"application/json"}
    async with httpx.AsyncClient(timeout=120) as client:
        response=await client.post(f"https://queue.fal.run/{model}",headers=headers,json=payload)
        if response.status_code>=400: raise ProviderError(f"fal.ai submit failed ({response.status_code}): {response.text[:1000]}")
        job=response.json()
        status_url=job.get("status_url"); response_url=job.get("response_url")
        if not status_url or not response_url: raise ProviderError("fal.ai response did not include status_url/response_url.")
        deadline=time.monotonic()+float(os.getenv("FAL_TIMEOUT_SECONDS","1800"))
        while time.monotonic()<deadline:
            status=await client.get(status_url,headers=headers)
            status.raise_for_status()
            state=status.json().get("status")
            if state=="COMPLETED": break
            if state in {"FAILED","CANCELLED"}: raise ProviderError(f"fal.ai job {state}: {status.text[:1000]}")
            await asyncio.sleep(5)
        else: raise ProviderError("fal.ai generation timed out; check the job in your fal.ai dashboard.")
        result=await client.get(response_url,headers=headers); result.raise_for_status()
    data=result.json()
    urls=[]
    def walk(value):
        if isinstance(value,dict):
            for k,v in value.items():
                if k in {"url","video_url"} and isinstance(v,str) and v.startswith("https://"): urls.append(v)
                else: walk(v)
        elif isinstance(value,list):
            for item in value: walk(item)
    walk(data)
    urls=list(dict.fromkeys(urls))
    if not urls: raise ProviderError("fal.ai completed but no HTTPS media URL was found in its response.")
    out=Path(output_dir); out.mkdir(parents=True,exist_ok=True)
    saved=[]
    async with httpx.AsyncClient(timeout=300,follow_redirects=True) as client:
        for i,url in enumerate(urls,1):
            parsed=urlparse(url)
            if parsed.scheme!="https": continue
            media=await client.get(url); media.raise_for_status()
            path=out/f"generated-{i:02d}.mp4"
            path.write_bytes(media.content); saved.append(str(path))
    if not saved: raise ProviderError("No generated video file could be downloaded.")
    return saved
