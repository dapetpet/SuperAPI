from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from database import get_db
import models
import schemas

router = APIRouter()

# --- Providers ---
@router.post("/providers", response_model=schemas.ProviderResponse)
def create_provider(provider: schemas.ProviderCreate, db: Session = Depends(get_db)):
    db_provider = models.Provider(**provider.model_dump())
    db.add(db_provider)
    db.commit()
    db.refresh(db_provider)
    return db_provider

@router.get("/providers", response_model=List[schemas.ProviderResponse])
def get_providers(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return db.query(models.Provider).offset(skip).limit(limit).all()

@router.delete("/providers/{provider_id}")
def delete_provider(provider_id: str, db: Session = Depends(get_db)):
    provider = db.query(models.Provider).filter(models.Provider.id == provider_id).first()
    if not provider:
        raise HTTPException(status_code=404, detail="Provider not found")
    db.delete(provider)
    db.commit()
    return {"message": "Provider deleted successfully"}

# --- LlmModels ---
@router.post("/models", response_model=schemas.LlmModelResponse)
def create_model(llm_model: schemas.LlmModelCreate, db: Session = Depends(get_db)):
    db_model = models.LlmModel(**llm_model.model_dump())
    db.add(db_model)
    db.commit()
    db.refresh(db_model)
    return db_model

@router.get("/models", response_model=List[schemas.LlmModelResponse])
def get_models(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return db.query(models.LlmModel).offset(skip).limit(limit).all()

@router.delete("/models/{model_id}")
def delete_model(model_id: str, db: Session = Depends(get_db)):
    llm_model = db.query(models.LlmModel).filter(models.LlmModel.id == model_id).first()
    if not llm_model:
        raise HTTPException(status_code=404, detail="Model not found")
    db.delete(llm_model)
    db.commit()
    return {"message": "Model deleted successfully"}

# --- Projects ---
@router.post("/projects", response_model=schemas.ProjectResponse)
def create_project(project: schemas.ProjectCreate, db: Session = Depends(get_db)):
    db_project = models.Project(**project.model_dump())
    db.add(db_project)
    db.commit()
    db.refresh(db_project)
    return db_project

@router.get("/projects", response_model=List[schemas.ProjectResponse])
def get_projects(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return db.query(models.Project).offset(skip).limit(limit).all()

@router.delete("/projects/{project_id}")
def delete_project(project_id: str, db: Session = Depends(get_db)):
    project = db.query(models.Project).filter(models.Project.id == project_id).first()
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    db.delete(project)
    db.commit()
    return {"message": "Project deleted successfully"}

# --- Routing Policies ---
@router.post("/routing-policies", response_model=schemas.RoutingPolicyResponse)
def create_routing_policy(policy: schemas.RoutingPolicyCreate, db: Session = Depends(get_db)):
    db_policy = models.RoutingPolicy(**policy.model_dump())
    db.add(db_policy)
    db.commit()
    db.refresh(db_policy)
    return db_policy

@router.get("/routing-policies", response_model=List[schemas.RoutingPolicyResponse])
def get_routing_policies(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return db.query(models.RoutingPolicy).offset(skip).limit(limit).all()

@router.delete("/routing-policies/{policy_id}")
def delete_routing_policy(policy_id: str, db: Session = Depends(get_db)):
    policy = db.query(models.RoutingPolicy).filter(models.RoutingPolicy.id == policy_id).first()
    if not policy:
        raise HTTPException(status_code=404, detail="Policy not found")
    db.delete(policy)
    db.commit()
    return {"message": "Policy deleted successfully"}

# --- Request Logs ---
@router.get("/logs", response_model=List[schemas.RequestLogResponse])
def get_logs(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return db.query(models.RequestLog).order_by(models.RequestLog.created_at.desc()).offset(skip).limit(limit).all()
