import os
import pytest
from providers.fal_video import generate_video, ProviderError

@pytest.mark.asyncio
async def test_fal_adapter_requires_credentials(monkeypatch, tmp_path):
    monkeypatch.delenv("FAL_KEY", raising=False)
    monkeypatch.delenv("FAL_VIDEO_MODEL", raising=False)
    with pytest.raises(ProviderError, match="FAL_KEY"):
        await generate_video("test shot", str(tmp_path))

def test_youtube_upload_requires_explicit_approval():
    from pathlib import Path
    source = Path("scripts/youtube_upload.py").read_text()
    assert 'ap.add_argument("--approved"' in source
    assert 'if not a.approved' in source
