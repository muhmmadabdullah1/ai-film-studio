from datetime import datetime
from pydantic import BaseModel, Field

class ProjectCreate(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    premise: str = ""
    language: str = "English"

class ProjectRead(BaseModel):
    id: int
    title: str
    premise: str
    language: str
    status: str
    created_at: datetime
    model_config = {"from_attributes": True}

class SceneCreate(BaseModel):
    scene_number: int = Field(ge=1)
    description: str = ""
    dialogue: str = ""
    duration_seconds: int = Field(default=6, ge=1, le=120)
