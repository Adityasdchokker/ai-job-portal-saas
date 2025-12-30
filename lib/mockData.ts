// Mock data for portfolio/demo purposes

export const mockJobs = [
  {
    id: 1,
    title: "Senior Full Stack Developer",
    description: "We are looking for an experienced Full Stack Developer to join our dynamic team. You will be responsible for developing and maintaining web applications using modern technologies.",
    requirements: ["5+ years of experience", "React, Node.js, TypeScript", "PostgreSQL", "AWS experience"],
    location: "San Francisco, CA",
    remote: true,
    salary_min: 120000,
    salary_max: 180000,
    job_type: "full-time",
    company_id: 1,
    created_at: new Date().toISOString(),
  },
  {
    id: 2,
    title: "AI/ML Engineer",
    description: "Join our AI team to build cutting-edge machine learning models for job matching. Work with TensorFlow, PyTorch, and large-scale data processing.",
    requirements: ["3+ years ML experience", "Python, TensorFlow", "NLP experience", "PhD or Master's in CS"],
    location: "New York, NY",
    remote: false,
    salary_min: 150000,
    salary_max: 220000,
    job_type: "full-time",
    company_id: 2,
    created_at: new Date().toISOString(),
  },
  {
    id: 3,
    title: "Frontend Developer",
    description: "Create beautiful and responsive user interfaces using React and Next.js. Work closely with designers to implement pixel-perfect designs.",
    requirements: ["2+ years React experience", "Next.js, TypeScript", "TailwindCSS", "Figma"],
    location: "Remote",
    remote: true,
    salary_min: 80000,
    salary_max: 120000,
    job_type: "full-time",
    company_id: 3,
    created_at: new Date().toISOString(),
  },
];

export const mockApplications = [
  {
    id: 1,
    job_id: 1,
    status: "interview",
    applied_at: new Date(Date.now() - 7 * 24 * 60 * 60 * 1000).toISOString(),
    job: { id: 1, title: "Senior Full Stack Developer" },
  },
  {
    id: 2,
    job_id: 2,
    status: "screening",
    applied_at: new Date(Date.now() - 3 * 24 * 60 * 60 * 1000).toISOString(),
    job: { id: 2, title: "AI/ML Engineer" },
  },
];

export const mockMatches = [
  {
    id: 1,
    job_id: 1,
    match_score: 95,
    matched_at: new Date().toISOString(),
    job: { id: 1, title: "Senior Full Stack Developer" },
  },
  {
    id: 2,
    job_id: 2,
    match_score: 88,
    matched_at: new Date().toISOString(),
    job: { id: 2, title: "AI/ML Engineer" },
  },
];

export const mockAnalytics = {
  total_applications: 12,
  active_jobs: 5,
  total_matches: 8,
  average_match_score: 87.5,
  applications_by_status: {
    applied: 3,
    screening: 2,
    interview: 4,
    offer: 2,
    hired: 1,
    rejected: 0,
  },
};

