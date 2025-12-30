from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import func
from datetime import datetime, timedelta

from database.database import get_db
from database.models import User, Job, Application, Match, Candidate, Recruiter
from api.routes.auth import get_current_user

router = APIRouter()

@router.get("/dashboard")
async def get_dashboard_analytics(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    if current_user.role.value == "recruiter":
        recruiter = db.query(Recruiter).filter(Recruiter.user_id == current_user.id).first()
        if not recruiter:
            raise HTTPException(status_code=404, detail="Recruiter profile not found")
        
        jobs = db.query(Job).filter(Job.recruiter_id == recruiter.id).all()
        job_ids = [job.id for job in jobs]
        
        total_applications = db.query(Application).filter(Application.job_id.in_(job_ids)).count()
        active_jobs = len([j for j in jobs if j.status.value == "active"])
        total_matches = db.query(Match).filter(Match.job_id.in_(job_ids)).count()
        
        # Applications by status
        applications_by_status = {}
        for status in ["applied", "screening", "interview", "offer", "hired", "rejected"]:
            count = db.query(Application).filter(
                Application.job_id.in_(job_ids),
                Application.status == status
            ).count()
            applications_by_status[status] = count
        
        return {
            "total_applications": total_applications,
            "active_jobs": active_jobs,
            "total_matches": total_matches,
            "applications_by_status": applications_by_status,
        }
    
    elif current_user.role.value == "candidate":
        candidate = db.query(Candidate).filter(Candidate.user_id == current_user.id).first()
        if not candidate:
            raise HTTPException(status_code=404, detail="Candidate profile not found")
        
        total_applications = db.query(Application).filter(Application.candidate_id == candidate.id).count()
        total_matches = db.query(Match).filter(Match.candidate_id == candidate.id).count()
        
        # Applications by status
        applications_by_status = {}
        for status in ["applied", "screening", "interview", "offer", "hired", "rejected"]:
            count = db.query(Application).filter(
                Application.candidate_id == candidate.id,
                Application.status == status
            ).count()
            applications_by_status[status] = count
        
        # Average match score
        avg_match_score = db.query(func.avg(Match.match_score)).filter(
            Match.candidate_id == candidate.id
        ).scalar() or 0
        
        return {
            "total_applications": total_applications,
            "total_matches": total_matches,
            "average_match_score": round(avg_match_score, 2),
            "applications_by_status": applications_by_status,
        }
    
    elif current_user.role.value == "admin":
        total_users = db.query(User).count()
        total_jobs = db.query(Job).count()
        total_applications = db.query(Application).count()
        total_matches = db.query(Match).count()
        
        return {
            "total_users": total_users,
            "total_jobs": total_jobs,
            "total_applications": total_applications,
            "total_matches": total_matches,
        }
    
    raise HTTPException(status_code=403, detail="Not authorized")

@router.get("/jobs/{job_id}")
async def get_job_analytics(
    job_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    job = db.query(Job).filter(Job.id == job_id).first()
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    
    # Check authorization
    if current_user.role.value == "recruiter":
        recruiter = db.query(Recruiter).filter(Recruiter.user_id == current_user.id).first()
        if not recruiter or job.recruiter_id != recruiter.id:
            raise HTTPException(status_code=403, detail="Not authorized")
    
    total_applications = db.query(Application).filter(Application.job_id == job_id).count()
    total_matches = db.query(Match).filter(Match.job_id == job_id).count()
    
    # Applications by status
    applications_by_status = {}
    for status in ["applied", "screening", "interview", "offer", "hired", "rejected"]:
        count = db.query(Application).filter(
            Application.job_id == job_id,
            Application.status == status
        ).count()
        applications_by_status[status] = count
    
    # Average match score
    avg_match_score = db.query(func.avg(Match.match_score)).filter(
        Match.job_id == job_id
    ).scalar() or 0
    
    return {
        "job_id": job_id,
        "total_applications": total_applications,
        "total_matches": total_matches,
        "average_match_score": round(avg_match_score, 2),
        "applications_by_status": applications_by_status,
    }

@router.get("/candidates")
async def get_candidate_analytics(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    if current_user.role.value not in ["admin", "recruiter"]:
        raise HTTPException(status_code=403, detail="Not authorized")
    
    total_candidates = db.query(Candidate).count()
    candidates_with_resumes = db.query(Candidate).filter(Candidate.resume_url != None).count()
    
    return {
        "total_candidates": total_candidates,
        "candidates_with_resumes": candidates_with_resumes,
    }

