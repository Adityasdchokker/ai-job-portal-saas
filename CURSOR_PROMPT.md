# Cursor Prompt: AI Job Portal SaaS

Build a complete AI-powered job portal SaaS platform with the following specifications:

## PROJECT OVERVIEW
Create an enterprise SaaS platform that uses AI to match candidates with jobs, reducing hiring time by 70%. The platform should have a modern UI, real-time features, and comprehensive analytics.

## TECH STACK
- **Frontend**: Next.js 15, TypeScript, TailwindCSS, Framer Motion
- **Backend**: Python FastAPI, Node.js (for real-time features)
- **Database**: PostgreSQL (main), Redis (cache/sessions)
- **AI/ML**: Python with TensorFlow/PyTorch for job matching
- **Real-time**: WebSockets (Socket.io), Server-Sent Events
- **Search**: Elasticsearch for job/candidate search
- **Queue**: RabbitMQ for background jobs
- **Cloud**: AWS (EC2, S3, RDS, Lambda)
- **Authentication**: NextAuth.js, JWT

## CORE FEATURES TO IMPLEMENT

### 1. User Management
- Multi-role system: Admin, Recruiter, Candidate
- Registration/Login with email verification
- Profile management (candidates and recruiters)
- OAuth integration (Google, LinkedIn)
- Password reset functionality

### 2. Job Management
- Job posting creation/editing
- Job categories and tags
- Salary ranges, location, remote options
- Job status (Active, Paused, Closed)
- Bulk job operations
- Job analytics (views, applications, matches)

### 3. AI-Powered Matching
- ML model to match candidates with jobs (95% accuracy target)
- Match score calculation
- Skills-based matching
- Experience level matching
- Location preference matching
- Real-time match updates

### 4. Candidate Management
- Resume upload and parsing
- Skills extraction from resume
- Candidate search and filtering
- Application tracking
- Candidate pipeline (Applied → Screening → Interview → Offer → Hired)
- Notes and tags for candidates

### 5. Application System
- One-click apply functionality
- Application status tracking
- Application history
- Cover letter attachment
- Application analytics

### 6. Real-time Notifications
- Job match alerts
- Application status updates
- Interview invitations
- New job postings (for candidates)
- New applications (for recruiters)
- Email notifications
- In-app notifications

### 7. Analytics Dashboard
- Recruiter dashboard:
  - Total applications
  - Active job postings
  - Match rate
  - Time-to-hire metrics
  - Source of candidates
- Candidate dashboard:
  - Applications sent
  - Match score trends
  - Profile views
  - Interview invitations
- Admin dashboard:
  - Platform-wide metrics
  - User statistics
  - Revenue metrics
  - System health

### 8. Search & Filtering
- Advanced job search (keywords, location, salary, type)
- Candidate search for recruiters
- Saved searches
- Search alerts
- Elasticsearch integration

### 9. Messaging System
- In-app messaging between recruiters and candidates
- Email integration
- Message templates
- Read receipts
- File attachments

### 10. Subscription & Billing
- Multiple subscription tiers (Free, Basic, Pro, Enterprise)
- Stripe integration for payments
- Usage limits per tier
- Invoice generation
- Billing history

## DATABASE SCHEMA

```sql
-- Users
users (id, email, password_hash, role, name, created_at, updated_at, email_verified)

-- Companies
companies (id, name, logo, description, website, created_at)

-- Recruiters
recruiters (id, user_id, company_id, title, phone, created_at)

-- Candidates
candidates (id, user_id, resume_url, skills[], experience_years, location, created_at)

-- Jobs
jobs (id, company_id, recruiter_id, title, description, requirements[], location, salary_min, salary_max, job_type, status, created_at, updated_at)

-- Applications
applications (id, job_id, candidate_id, status, cover_letter, applied_at, updated_at)

-- Matches (AI-generated)
matches (id, job_id, candidate_id, match_score, matched_at, status)

-- Notifications
notifications (id, user_id, type, title, message, read, created_at)

-- Subscriptions
subscriptions (id, company_id, plan, status, current_period_end, stripe_subscription_id)
```

## API ENDPOINTS

### Authentication
- POST /api/auth/register
- POST /api/auth/login
- POST /api/auth/logout
- POST /api/auth/forgot-password
- POST /api/auth/reset-password
- GET /api/auth/me

### Jobs
- GET /api/jobs (list with filters)
- GET /api/jobs/:id
- POST /api/jobs (create)
- PUT /api/jobs/:id
- DELETE /api/jobs/:id
- GET /api/jobs/:id/analytics

### Applications
- POST /api/applications
- GET /api/applications (list with filters)
- GET /api/applications/:id
- PUT /api/applications/:id/status

### Matches
- GET /api/matches (for candidate or recruiter)
- POST /api/matches/generate (trigger AI matching)
- GET /api/matches/:id

### Candidates
- GET /api/candidates (search)
- GET /api/candidates/:id
- PUT /api/candidates/:id
- POST /api/candidates/resume-upload

### Notifications
- GET /api/notifications
- PUT /api/notifications/:id/read
- PUT /api/notifications/read-all

### Analytics
- GET /api/analytics/dashboard
- GET /api/analytics/jobs/:id
- GET /api/analytics/candidates

## FILE STRUCTURE

```
ai-job-portal-saas/
├── frontend/
│   ├── app/
│   │   ├── (auth)/
│   │   │   ├── login/
│   │   │   ├── register/
│   │   │   └── forgot-password/
│   │   ├── (dashboard)/
│   │   │   ├── dashboard/
│   │   │   ├── jobs/
│   │   │   ├── candidates/
│   │   │   ├── applications/
│   │   │   └── analytics/
│   │   ├── api/
│   │   └── layout.tsx
│   ├── components/
│   │   ├── auth/
│   │   ├── jobs/
│   │   ├── candidates/
│   │   ├── applications/
│   │   ├── dashboard/
│   │   ├── notifications/
│   │   └── ui/
│   ├── lib/
│   │   ├── api.ts
│   │   ├── auth.ts
│   │   └── utils.ts
│   └── public/
├── backend/
│   ├── api/
│   │   ├── routes/
│   │   ├── middleware/
│   │   └── controllers/
│   ├── models/
│   ├── services/
│   │   ├── matching/
│   │   ├── notifications/
│   │   └── analytics/
│   ├── ml/
│   │   ├── models/
│   │   ├── training/
│   │   └── inference/
│   └── main.py
├── database/
│   ├── migrations/
│   └── seeds/
└── infrastructure/
    └── docker-compose.yml
```

## UI/UX REQUIREMENTS

### Design System
- Modern, clean interface
- Professional color scheme (blue/white primary)
- Responsive design (mobile-first)
- Dark mode support
- Accessible (WCAG AA)

### Key Pages
1. **Landing Page**: Hero, features, pricing, testimonials
2. **Login/Register**: Clean forms with validation
3. **Dashboard**: Overview cards, charts, quick actions
4. **Job Listings**: Grid/list view, filters sidebar, search bar
5. **Job Details**: Full job description, apply button, company info
6. **Candidate Profile**: Resume, skills, experience, match scores
7. **Application Tracking**: Pipeline view, status updates
8. **Analytics**: Charts, graphs, metrics cards

## AI MATCHING ALGORITHM

Implement a machine learning model that:
1. Analyzes job requirements (skills, experience, location)
2. Matches with candidate profiles (resume, skills, experience)
3. Calculates match score (0-100)
4. Considers:
   - Skills overlap (weight: 40%)
   - Experience match (weight: 30%)
   - Location preference (weight: 20%)
   - Education level (weight: 10%)
5. Returns top matches sorted by score

## IMPLEMENTATION STEPS

1. **Setup Project**
   - Initialize Next.js with TypeScript
   - Setup FastAPI backend
   - Configure PostgreSQL database
   - Setup Redis for caching
   - Configure environment variables

2. **Authentication System**
   - Implement NextAuth.js
   - Create user registration/login
   - Add email verification
   - Setup JWT tokens
   - Add OAuth providers

3. **Database Setup**
   - Create all tables with migrations
   - Setup relationships
   - Add indexes for performance
   - Seed initial data

4. **User Management**
   - Profile pages
   - Role-based access control
   - User settings

5. **Job Management**
   - Job CRUD operations
   - Job listing page
   - Job detail page
   - Job analytics

6. **Candidate Management**
   - Resume upload/parsing
   - Profile management
   - Candidate search

7. **Application System**
   - Application submission
   - Application tracking
   - Status updates

8. **AI Matching**
   - Train ML model
   - Implement matching service
   - Create match generation API
   - Display matches in UI

9. **Notifications**
   - Real-time notification system
   - Email notifications
   - In-app notifications
   - Notification preferences

10. **Analytics**
    - Dashboard components
    - Data aggregation
    - Charts and graphs
    - Export functionality

11. **Search**
    - Elasticsearch setup
    - Search API
    - Advanced filters
    - Search UI

12. **Messaging**
    - In-app messaging
    - Real-time chat
    - Email integration

13. **Billing**
    - Stripe integration
    - Subscription management
    - Usage tracking
    - Invoice generation

14. **Testing & Deployment**
    - Unit tests
    - Integration tests
    - E2E tests
    - Deploy to AWS

## SUCCESS CRITERIA

- ✅ Complete authentication system
- ✅ Job posting and management
- ✅ Candidate profiles and resumes
- ✅ Application system
- ✅ AI matching with 90%+ accuracy
- ✅ Real-time notifications
- ✅ Analytics dashboard
- ✅ Responsive design
- ✅ Production-ready deployment

## ADDITIONAL NOTES

- Use TypeScript for type safety
- Implement proper error handling
- Add loading states and skeletons
- Optimize for performance (lazy loading, caching)
- Add comprehensive logging
- Implement rate limiting
- Add API documentation (Swagger)
- Security: Input validation, SQL injection prevention, XSS protection

---

**Build this complete project with all features, proper architecture, and production-ready code. Make it enterprise-grade and scalable.**

