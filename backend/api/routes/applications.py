from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

from database.database import get_db
from database.models import Application, ApplicationStatus, User, Candidate, Job, Recruiter
from api.routes.auth import get_current_user

router = APIRouter()

class ApplicationCreate(BaseModel):
    job_id: int
    cover_letter: Optional[str] = None

class ApplicationUpdate(BaseModel):
    status: ApplicationStatus

class ApplicationResponse(BaseModel):
    id: int
    job_id: int
    candidate_id: int
    status: ApplicationStatus
    cover_letter: Optional[str]
    applied_at: datetime
    updated_at: Optional[datetime]

    class Config:
        from_attributes = True

@router.post("", response_model=ApplicationResponse)
async def create_application(
    application_data: ApplicationCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    if current_user.role.value != "candidate":
        raise HTTPException(status_code=403, detail="Only candidates can apply")
    
    # Check if job exists
    job = db.query(Job).filter(Job.id == application_data.job_id).first()
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    
    if job.status.value != "active":
        raise HTTPException(status_code=400, detail="Job is not active")
    
    # Get candidate profile
    candidate = db.query(Candidate).filter(Candidate.user_id == current_user.id).first()
    if not candidate:
        raise HTTPException(status_code=404, detail="Candidate profile not found")
    
    # Check if already applied
    existing = db.query(Application).filter(
        Application.job_id == application_data.job_id,
        Application.candidate_id == candidate.id
    ).first()
    if existing:
        raise HTTPException(status_code=400, detail="Already applied to this job")
    
    application = Application(
        job_id=application_data.job_id,
        candidate_id=candidate.id,
        cover_letter=application_data.cover_letter,
        status=ApplicationStatus.APPLIED
    )
    db.add(application)
    db.commit()
    db.refresh(application)
    return application

@router.get("", response_model=List[ApplicationResponse])
async def get_applications(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=100),
    job_id: Optional[int] = None,
    status: Optional[ApplicationStatus] = None,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    query = db.query(Application)
    
    if current_user.role.value == "candidate":
        candidate = db.query(Candidate).filter(Candidate.user_id == current_user.id).first()
        if candidate:
            query = query.filter(Application.candidate_id == candidate.id)
    elif current_user.role.value == "recruiter":
        recruiter = db.query(Recruiter).filter(Recruiter.user_id == current_user.id).first()
        if recruiter:
            jobs = db.query(Job).filter(Job.recruiter_id == recruiter.id).all()
            job_ids = [job.id for job in jobs]
            query = query.filter(Application.job_id.in_(job_ids))
    
    if job_id:
        query = query.filter(Application.job_id == job_id)
    
    if status:
        query = query.filter(Application.status == status)
    
    applications = query.offset(skip).limit(limit).all()
    return applications

@router.get("/{application_id}", response_model=ApplicationResponse)
async def get_application(
    application_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    application = db.query(Application).filter(Application.id == application_id).first()
    if not application:
        raise HTTPException(status_code=404, detail="Application not found")
    
    # Check authorization
    if current_user.role.value == "candidate":
        candidate = db.query(Candidate).filter(Candidate.user_id == current_user.id).first()
        if not candidate or application.candidate_id != candidate.id:
            raise HTTPException(status_code=403, detail="Not authorized")
    elif current_user.role.value == "recruiter":
        recruiter = db.query(Recruiter).filter(Recruiter.user_id == current_user.id).first()
        if recruiter:
            job = db.query(Job).filter(Job.id == application.job_id).first()
            if not job or job.recruiter_id != recruiter.id:
                raise HTTPException(status_code=403, detail="Not authorized")
    
    return application

@router.put("/{application_id}/status", response_model=ApplicationResponse)
async def update_application_status(
    application_id: int,
    update_data: ApplicationUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    if current_user.role.value != "recruiter":
        raise HTTPException(status_code=403, detail="Only recruiters can update application status")
    
    application = db.query(Application).filter(Application.id == application_id).first()
    if not application:
        raise HTTPException(status_code=404, detail="Application not found")
    
    recruiter = db.query(Recruiter).filter(Recruiter.user_id == current_user.id).first()
    if recruiter:
        job = db.query(Job).filter(Job.id == application.job_id).first()
        if not job or job.recruiter_id != recruiter.id:
            raise HTTPException(status_code=403, detail="Not authorized")
    
    application.status = update_data.status
    db.commit()
    db.refresh(application)
    return application

