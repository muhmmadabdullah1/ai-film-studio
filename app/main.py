from fastapi import FastAPI
from app.config import settings
from app.database import Base, engine
from app.routers import health, projects

Base.metadata.create_all(bind=engine)

app = FastAPI(title=settings.app_name, version="0.1.0")
app.include_router(health.router)
app.include_router(projects.router)

@app.get("/")
def root():
    return {"name": settings.app_name, "docs": "/docs", "health": "/health"}
