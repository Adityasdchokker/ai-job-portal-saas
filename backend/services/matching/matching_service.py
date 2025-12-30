from sqlalchemy.orm import Session
from typing import List
from database.models import Job, Candidate, Match
from ml.inference.match_scorer import MatchScorer

class MatchingService:
    def __init__(self):
        self.match_scorer = MatchScorer()
    
    async def generate_matches_for_job(self, job_id: int, db: Session) -> List[Match]:
        """Generate matches for a specific job"""
        job = db.query(Job).filter(Job.id == job_id).first()
        if not job:
            return []
        
        # Get all candidates
        candidates = db.query(Candidate).all()
        matches = []
        
        for candidate in candidates:
            # Calculate match score
            score = self.match_scorer.calculate_match_score(job, candidate)
            
            # Only create match if score is above threshold (e.g., 60%)
            if score >= 60:
                # Check if match already exists
                existing_match = db.query(Match).filter(
                    Match.job_id == job_id,
                    Match.candidate_id == candidate.id
                ).first()
                
                if not existing_match:
                    match = Match(
                        job_id=job_id,
                        candidate_id=candidate.id,
                        match_score=score,
                        status="pending"
                    )
                    db.add(match)
                    matches.append(match)
                else:
                    # Update existing match score
                    existing_match.match_score = score
                    matches.append(existing_match)
        
        db.commit()
        return matches
    
    async def generate_matches_for_candidate(self, candidate_id: int, db: Session) -> List[Match]:
        """Generate matches for a specific candidate"""
        candidate = db.query(Candidate).filter(Candidate.id == candidate_id).first()
        if not candidate:
            return []
        
        # Get all active jobs
        jobs = db.query(Job).filter(Job.status == "active").all()
        matches = []
        
        for job in jobs:
            score = self.match_scorer.calculate_match_score(job, candidate)
            
            if score >= 60:
                existing_match = db.query(Match).filter(
                    Match.job_id == job.id,
                    Match.candidate_id == candidate_id
                ).first()
                
                if not existing_match:
                    match = Match(
                        job_id=job.id,
                        candidate_id=candidate_id,
                        match_score=score,
                        status="pending"
                    )
                    db.add(match)
                    matches.append(match)
                else:
                    existing_match.match_score = score
                    matches.append(existing_match)
        
        db.commit()
        return matches

