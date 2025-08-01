from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select
from models.projects import Project
from config import get_session
from dependencies.auth import get_current_user, get_admin_user

router = APIRouter(prefix="/projects", tags=["Projects"])

@router.post("/", dependencies=[Depends(get_admin_user)])
def create_project(project: Project, db: Session = Depends(get_session)):
    db.add(project)
    db.commit()
    db.refresh(project)
    return project

@router.get("/")
def list_projects(db: Session = Depends(get_session)):
    return db.exec(select(Project)).all()

@router.put("/{project_id}", dependencies=[Depends(get_admin_user)])
def update_project(project_id: int, project: Project, db: Session = Depends(get_session)):
    db_project = db.get(Project, project_id)
    if not db_project:
        raise HTTPException(status_code=404, detail="Project not found")
    for key, value in project.dict(exclude_unset=True).items():
        setattr(db_project, key, value)
    db.commit()
    db.refresh(db_project)
    return db_project

@router.delete("/{project_id}", dependencies=[Depends(get_admin_user)])
def delete_project(project_id: int, db: Session = Depends(get_session)):
    project = db.get(Project, project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Not found")
    db.delete(project)
    db.commit()
    return {"message": "Deleted successfully"}
