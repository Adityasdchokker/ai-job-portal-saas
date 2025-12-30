from fastapi import APIRouter, Depends, HTTPException, status, Query, UploadFile, File
from sqlalchemy.orm import Session
from sqlalchemy import or_
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

from database.database import get_db
from database.models import Candidate, User, Recruiter
from api.routes.auth import get_current_user

router = APIRouter()

class CandidateUpdate(BaseModel):
    skills: Optional[List[str]] = None
    experience_years: Optional[int] = None
    location: Optional[str] = None
    education_level: Optional[str] = None

class CandidateResponse(BaseModel):
    id: int
    user_id: int
    resume_url: Optional[str]
    skills: List[str]
    experience_years: int
    location: Optional[str]
    education_level: Optional[str]
    created_at: datetime

    class Config:
        from_attributes = True

@router.get("", response_model=List[CandidateResponse])
async def search_candidates(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=100),
    search: Optional[str] = None,
    skills: Optional[str] = None,
    location: Optional[str] = None,
    min_experience: Optional[int] = None,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    if current_user.role.value not in ["admin", "recruiter"]:
        raise HTTPException(status_code=403, detail="Not authorized")
    
    query = db.query(Candidate)
    
    if search:
        # Search in user name
        users = db.query(User).filter(User.name.ilike(f"%{search}%")).all()
        user_ids = [user.id for user in users]
        query = query.filter(Candidate.user_id.in_(user_ids))
    
    if skills:
        skill_list = [s.strip() for s in skills.split(",")]
        # Filter candidates who have any of the skills
        query = query.filter(
            or_(*[Candidate.skills.contains([skill]) for skill in skill_list])
        )
    
    if location:
        query = query.filter(Candidate.location.ilike(f"%{location}%"))
    
    if min_experience:
        query = query.filter(Candidate.experience_years >= min_experience)
    
    candidates = query.offset(skip).limit(limit).all()
    return candidates

@router.get("/{candidate_id}", response_model=CandidateResponse)
async def get_candidate(
    candidate_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    candidate = db.query(Candidate).filter(Candidate.id == candidate_id).first()
    if not candidate:
        raise HTTPException(status_code=404, detail="Candidate not found")
    
    # Check authorization
    if current_user.role.value == "candidate":
        if candidate.user_id != current_user.id:
            raise HTTPException(status_code=403, detail="Not authorized")
    
    return candidate

@router.put("/{candidate_id}", response_model=CandidateResponse)
async def update_candidate(
    candidate_id: int,
    update_data: CandidateUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    candidate = db.query(Candidate).filter(Candidate.id == candidate_id).first()
    if not candidate:
        raise HTTPException(status_code=404, detail="Candidate not found")
    
    # Check authorization
    if current_user.role.value == "candidate":
        if candidate.user_id != current_user.id:
            raise HTTPException(status_code=403, detail="Not authorized")
    
    update_dict = update_data.dict(exclude_unset=True)
    for field, value in update_dict.items():
        setattr(candidate, field, value)
    
    db.commit()
    db.refresh(candidate)
    return candidate

@router.post("/resume-upload")
async def upload_resume(
    file: UploadFile = File(...),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    if current_user.role.value != "candidate":
        raise HTTPException(status_code=403, detail="Only candidates can upload resumes")
    
    candidate = db.query(Candidate).filter(Candidate.user_id == current_user.id).first()
    if not candidate:
        raise HTTPException(status_code=404, detail="Candidate profile not found")
    
    # TODO: Upload file to S3 and parse resume
    # For now, just return a placeholder
    resume_url = f"resumes/{current_user.id}/{file.filename}"
    
    candidate.resume_url = resume_url
    db.commit()
    
    return {"message": "Resume uploaded successfully", "resume_url": resume_url}

