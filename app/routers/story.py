from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
import httpx
from app.config import settings
from app.database import get_db
from app.models import Project
from app.services.story import create_story_outline, ProviderNotConfigured

router = APIRouter(prefix="/projects", tags=["story"])

@router.post("/{project_id}/generate-outline")
async def generate_outline(project_id: int, db: Session = Depends(get_db)):
    project = db.get(Project, project_id)
    if project is None:
        raise HTTPException(status_code=404, detail="Project not found")
    try:
        outline = await create_story_outline(project.title, project.premise, project.language)
        return {"project_id": project.id, "outline": outline, "provider_model": settings.llm_model}
    except ProviderNotConfigured as exc:
        raise HTTPException(status_code=503, detail=str(exc))
    except httpx.HTTPStatusError as exc:
        raise HTTPException(status_code=502, detail=f"AI provider returned HTTP {exc.response.status_code}")
    except (httpx.HTTPError, KeyError, IndexError, TypeError, ValueError):
        raise HTTPException(status_code=502, detail="AI provider request failed or returned an unexpected response.")
