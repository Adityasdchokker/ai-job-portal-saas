from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

from database.database import get_db
from database.models import Match, User, Candidate, Job, Recruiter
from api.routes.auth import get_current_user
from services.matching.matching_service import MatchingService

router = APIRouter()
matching_service = MatchingService()

class MatchResponse(BaseModel):
    id: int
    job_id: int
    candidate_id: int
    match_score: float
    matched_at: datetime
    status: str
    job: Optional[dict] = None
    candidate: Optional[dict] = None

    class Config:
        from_attributes = True

@router.get("", response_model=List[MatchResponse])
async def get_matches(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=100),
    min_score: Optional[float] = Query(None, ge=0, le=100),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    query = db.query(Match)
    
    if current_user.role.value == "candidate":
        candidate = db.query(Candidate).filter(Candidate.user_id == current_user.id).first()
        if candidate:
            query = query.filter(Match.candidate_id == candidate.id)
    elif current_user.role.value == "recruiter":
        recruiter = db.query(Recruiter).filter(Recruiter.user_id == current_user.id).first()
        if recruiter:
            jobs = db.query(Job).filter(Job.recruiter_id == recruiter.id).all()
            job_ids = [job.id for job in jobs]
            query = query.filter(Match.job_id.in_(job_ids))
    
    if min_score:
        query = query.filter(Match.match_score >= min_score)
    
    matches = query.order_by(Match.match_score.desc()).offset(skip).limit(limit).all()
    
    # Include job and candidate details
    result = []
    for match in matches:
        match_dict = {
            "id": match.id,
            "job_id": match.job_id,
            "candidate_id": match.candidate_id,
            "match_score": match.match_score,
            "matched_at": match.matched_at,
            "status": match.status,
        }
        
        job = db.query(Job).filter(Job.id == match.job_id).first()
        if job:
            match_dict["job"] = {
                "id": job.id,
                "title": job.title,
                "company_id": job.company_id,
            }
        
        candidate = db.query(Candidate).filter(Candidate.id == match.candidate_id).first()
        if candidate:
            match_dict["candidate"] = {
                "id": candidate.id,
                "user_id": candidate.user_id,
            }
        
        result.append(match_dict)
    
    return result

@router.get("/{match_id}", response_model=MatchResponse)
async def get_match(
    match_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    match = db.query(Match).filter(Match.id == match_id).first()
    if not match:
        raise HTTPException(status_code=404, detail="Match not found")
    
    # Check authorization
    if current_user.role.value == "candidate":
        candidate = db.query(Candidate).filter(Candidate.user_id == current_user.id).first()
        if not candidate or match.candidate_id != candidate.id:
            raise HTTPException(status_code=403, detail="Not authorized")
    elif current_user.role.value == "recruiter":
        recruiter = db.query(Recruiter).filter(Recruiter.user_id == current_user.id).first()
        if recruiter:
            job = db.query(Job).filter(Job.id == match.job_id).first()
            if not job or job.recruiter_id != recruiter.id:
                raise HTTPException(status_code=403, detail="Not authorized")
    
    return match

@router.post("/generate")
async def generate_matches(
    job_id: Optional[int] = None,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    if current_user.role.value not in ["admin", "recruiter"]:
        raise HTTPException(status_code=403, detail="Not authorized")
    
    if job_id:
        # Generate matches for specific job
        job = db.query(Job).filter(Job.id == job_id).first()
        if not job:
            raise HTTPException(status_code=404, detail="Job not found")
        
        matches = await matching_service.generate_matches_for_job(job_id, db)
    else:
        # Generate matches for all active jobs
        jobs = db.query(Job).filter(Job.status == "active").all()
        matches = []
        for job in jobs:
            job_matches = await matching_service.generate_matches_for_job(job.id, db)
            matches.extend(job_matches)
    
    return {"message": "Matches generated successfully", "count": len(matches)}

