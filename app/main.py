from pathlib import Path
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from app.config import settings
from app.database import Base, engine
from app.routers import health, projects, scenes, dashboard, story

Base.metadata.create_all(bind=engine)

app = FastAPI(title=settings.app_name, version="0.3.0", description="Plan and track AI-assisted film projects.")
app.mount("/static", StaticFiles(directory=Path(__file__).parent / "static"), name="static")
app.include_router(health.router)
app.include_router(projects.router)
app.include_router(scenes.router)
app.include_router(dashboard.router)
app.include_router(story.router)

@app.get("/")
def root():
    return {"name": settings.app_name, "dashboard": "/dashboard", "docs": "/docs", "health": "/health"}
