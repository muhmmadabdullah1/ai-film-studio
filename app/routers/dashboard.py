from fastapi import APIRouter
from fastapi.responses import FileResponse
from pathlib import Path

router = APIRouter(tags=["dashboard"])
INDEX = Path(__file__).resolve().parents[1] / "static" / "index.html"

@router.get("/dashboard", include_in_schema=False)
def dashboard():
    return FileResponse(INDEX)
