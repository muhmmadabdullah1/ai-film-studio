from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import Project, Scene
from app.schemas import SceneCreate

router = APIRouter(prefix="/projects/{project_id}/scenes", tags=["scenes"])

@router.get("")
def list_scenes(project_id: int, db: Session = Depends(get_db)):
    if db.get(Project, project_id) is None:
        raise HTTPException(status_code=404, detail="Project not found")
    return db.query(Scene).filter(Scene.project_id == project_id).order_by(Scene.scene_number).all()

@router.post("", status_code=201)
def create_scene(project_id: int, payload: SceneCreate, db: Session = Depends(get_db)):
    if db.get(Project, project_id) is None:
        raise HTTPException(status_code=404, detail="Project not found")
    exists = db.query(Scene).filter_by(project_id=project_id, scene_number=payload.scene_number).first()
    if exists:
        raise HTTPException(status_code=409, detail="Scene number already exists")
    scene = Scene(project_id=project_id, **payload.model_dump())
    db.add(scene)
    db.commit()
    db.refresh(scene)
    return scene

@router.delete("/{scene_id}", status_code=204)
def delete_scene(project_id: int, scene_id: int, db: Session = Depends(get_db)):
    scene = db.query(Scene).filter_by(id=scene_id, project_id=project_id).first()
    if scene is None:
        raise HTTPException(status_code=404, detail="Scene not found")
    db.delete(scene)
    db.commit()
