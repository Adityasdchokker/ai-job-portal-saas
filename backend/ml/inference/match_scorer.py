from typing import List
from database.models import Job, Candidate

class MatchScorer:
    """
    AI-powered match scoring algorithm
    Considers:
    - Skills overlap (40%)
    - Experience match (30%)
    - Location preference (20%)
    - Education level (10%)
    """
    
    def calculate_match_score(self, job: Job, candidate: Candidate) -> float:
        """Calculate match score between job and candidate (0-100)"""
        
        # Skills overlap (40%)
        skills_score = self._calculate_skills_score(job.requirements, candidate.skills)
        
        # Experience match (30%)
        experience_score = self._calculate_experience_score(job, candidate)
        
        # Location preference (20%)
        location_score = self._calculate_location_score(job, candidate)
        
        # Education level (10%)
        education_score = self._calculate_education_score(job, candidate)
        
        # Weighted average
        total_score = (
            skills_score * 0.4 +
            experience_score * 0.3 +
            location_score * 0.2 +
            education_score * 0.1
        )
        
        return round(total_score, 2)
    
    def _calculate_skills_score(self, job_requirements: List[str], candidate_skills: List[str]) -> float:
        """Calculate skills overlap score"""
        if not job_requirements or not candidate_skills:
            return 0.0
        
        # Normalize to lowercase
        job_reqs = [req.lower().strip() for req in job_requirements]
        candidate_skills_lower = [skill.lower().strip() for skill in candidate_skills]
        
        # Count matches
        matches = sum(1 for req in job_reqs if req in candidate_skills_lower)
        
        # Calculate percentage
        if len(job_reqs) == 0:
            return 0.0
        
        score = (matches / len(job_reqs)) * 100
        return min(score, 100.0)
    
    def _calculate_experience_score(self, job: Job, candidate: Candidate) -> float:
        """Calculate experience match score"""
        # Extract years from job description/requirements (simplified)
        # In production, use NLP to extract experience requirements
        required_years = self._extract_experience_from_job(job)
        
        if required_years == 0:
            return 50.0  # Neutral score if no requirement specified
        
        candidate_years = candidate.experience_years or 0
        
        if candidate_years >= required_years:
            return 100.0
        elif candidate_years >= required_years * 0.8:
            return 80.0
        elif candidate_years >= required_years * 0.6:
            return 60.0
        else:
            return max(0, (candidate_years / required_years) * 50)
    
    def _extract_experience_from_job(self, job: Job) -> int:
        """Extract required years of experience from job description"""
        # Simplified extraction - in production, use NLP
        text = (job.description + " " + " ".join(job.requirements)).lower()
        
        # Look for patterns like "X years", "X+ years", etc.
        import re
        patterns = [
            r'(\d+)\+?\s*years?',
            r'(\d+)\+?\s*yrs?',
        ]
        
        for pattern in patterns:
            matches = re.findall(pattern, text)
            if matches:
                return max([int(m) for m in matches])
        
        return 0
    
    def _calculate_location_score(self, job: Job, candidate: Candidate) -> float:
        """Calculate location match score"""
        if job.remote:
            return 100.0  # Remote jobs match everyone
        
        if not job.location or not candidate.location:
            return 50.0  # Neutral if location not specified
        
        job_location = job.location.lower().strip()
        candidate_location = candidate.location.lower().strip()
        
        # Exact match
        if job_location == candidate_location:
            return 100.0
        
        # City match (if both have city names)
        if job_location.split(",")[0] == candidate_location.split(",")[0]:
            return 80.0
        
        # Same country/state (simplified)
        if len(job_location.split(",")) > 1 and len(candidate_location.split(",")) > 1:
            job_state = job_location.split(",")[-1].strip()
            candidate_state = candidate_location.split(",")[-1].strip()
            if job_state == candidate_state:
                return 60.0
        
        return 20.0  # Different locations
    
    def _calculate_education_score(self, job: Job, candidate: Candidate) -> float:
        """Calculate education match score"""
        # Simplified - in production, parse education requirements from job description
        if not candidate.education_level:
            return 50.0  # Neutral if not specified
        
        # Basic scoring based on education level
        education_levels = {
            "high school": 25,
            "associate": 50,
            "bachelor": 75,
            "master": 90,
            "phd": 100,
        }
        
        candidate_edu = candidate.education_level.lower()
        for level, score in education_levels.items():
            if level in candidate_edu:
                return float(score)
        
        return 50.0  # Default neutral score

