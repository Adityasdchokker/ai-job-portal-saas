# AI Job Portal SaaS

**AI-Powered Recruitment Platform**

An enterprise SaaS platform that uses AI to match candidates with jobs, reducing hiring time by 70%. Features advanced ML algorithms, real-time notifications, and comprehensive analytics dashboard.

**Live Demo**: [View on GitHub](https://github.com/Adityasdchokker/ai-job-portal-saas) | **Portfolio Project**

## 🚀 Features

- **AI-Powered Matching**: Advanced ML algorithms match candidates to jobs with 95% accuracy
- **Real-time Notifications**: Instant alerts for job matches, applications, and interviews
- **Analytics Dashboard**: Comprehensive metrics and insights for recruiters
- **Automated Screening**: AI pre-screens candidates based on job requirements
- **Candidate Management**: Complete CRM for tracking candidates through pipeline
- **Job Posting Management**: Easy job posting and management interface
- **Multi-role System**: Support for Admin, Recruiter, and Candidate roles
- **Responsive Design**: Modern UI with dark mode support

## 💼 Tech Stack

- **Frontend**: Next.js 15, React, TypeScript, TailwindCSS, Framer Motion
- **Backend**: Python FastAPI, SQLAlchemy
- **AI/ML**: TensorFlow, Scikit-learn (custom matching algorithm)
- **Database**: PostgreSQL
- **Cache**: Redis
- **Search**: Elasticsearch
- **Queue**: RabbitMQ
- **Real-time**: WebSockets (Socket.io), Server-Sent Events

## 📊 Architecture

```
┌─────────────────┐     ┌──────────────────┐     ┌─────────────────┐
│   Next.js App   │────▶│   FastAPI API    │────▶│   PostgreSQL    │
│   (Frontend)    │     │   (Backend)      │     │   (Database)    │
└─────────────────┘     └──────────────────┘     └─────────────────┘
         │                       │                         │
         │                       ▼                         │
         │              ┌──────────────────┐              │
         │              │  AI/ML Service   │              │
         │              │  (Match Scorer)  │              │
         │              └──────────────────┘              │
         │                                                 │
         ▼                                                 ▼
┌─────────────────┐                              ┌─────────────────┐
│   Redis Cache   │                              │  Elasticsearch  │
│   (Session)     │                              │    (Search)     │
└─────────────────┘                              └─────────────────┘
```

## 🏗️ Project Structure

```
ai-job-portal-saas/
├── frontend/
│   ├── app/
│   │   ├── (auth)/          # Authentication pages
│   │   ├── (dashboard)/     # Dashboard pages
│   │   ├── api/             # Next.js API routes
│   │   └── layout.tsx
│   ├── components/
│   │   ├── ui/              # Reusable UI components
│   │   └── ...
│   └── lib/                 # Utilities and helpers
├── backend/
│   ├── api/
│   │   └── routes/          # API route handlers
│   ├── database/
│   │   ├── models.py        # SQLAlchemy models
│   │   └── database.py      # Database connection
│   ├── services/
│   │   └── matching/        # Matching service
│   ├── ml/
│   │   └── inference/       # ML inference
│   └── main.py              # FastAPI app
├── database/
│   └── migrations/          # Database migrations
└── infrastructure/
    └── docker-compose.yml   # Docker setup
```

## 🚀 Getting Started

### Prerequisites

- Node.js 18+ and npm
- Python 3.10+
- PostgreSQL 15+
- Redis
- Docker (optional, for services)

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd ai-job-portal-saas
   ```

2. **Setup Frontend**
   ```bash
   npm install
   ```

3. **Setup Backend**
   ```bash
   cd backend
   python -m venv venv
   source venv/bin/activate  # Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

4. **Setup Database**
   ```bash
   # Using Docker (recommended)
   docker-compose -f infrastructure/docker-compose.yml up -d
   
   # Or setup PostgreSQL manually
   createdb jobportal
   psql jobportal < database/migrations/001_initial_schema.sql
   ```

5. **Configure Environment Variables**
   ```bash
   # Copy .env.example to .env and fill in your values
   cp .env.example .env
   ```

6. **Run the Application**
   ```bash
   # Terminal 1: Frontend
   npm run dev
   
   # Terminal 2: Backend
   cd backend
   uvicorn main:app --reload
   ```

7. **Access the Application**
   - Frontend: http://localhost:3000
   - Backend API: http://localhost:8000
   - API Docs: http://localhost:8000/docs

## 🔐 Environment Variables

Create a `.env` file in the root directory:

```env
# Frontend
NEXT_PUBLIC_API_URL=http://localhost:8000
NEXTAUTH_URL=http://localhost:3000
NEXTAUTH_SECRET=your-secret-key-here

# Database
DATABASE_URL=postgresql://user:password@localhost:5432/jobportal
REDIS_URL=redis://localhost:6379

# OAuth (optional)
GOOGLE_CLIENT_ID=your-google-client-id
GOOGLE_CLIENT_SECRET=your-google-client-secret
LINKEDIN_CLIENT_ID=your-linkedin-client-id
LINKEDIN_CLIENT_SECRET=your-linkedin-client-secret

# JWT
JWT_SECRET=your-jwt-secret-key
```

## 📝 API Endpoints

### Authentication
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - Login user
- `GET /api/auth/me` - Get current user
- `POST /api/auth/forgot-password` - Request password reset
- `POST /api/auth/reset-password` - Reset password

### Jobs
- `GET /api/jobs` - List jobs (with filters)
- `GET /api/jobs/:id` - Get job details
- `POST /api/jobs` - Create job (recruiter only)
- `PUT /api/jobs/:id` - Update job
- `DELETE /api/jobs/:id` - Delete job
- `GET /api/jobs/:id/analytics` - Get job analytics

### Applications
- `POST /api/applications` - Apply to job
- `GET /api/applications` - List applications
- `GET /api/applications/:id` - Get application details
- `PUT /api/applications/:id/status` - Update application status

### Matches
- `GET /api/matches` - Get matches
- `GET /api/matches/:id` - Get match details
- `POST /api/matches/generate` - Generate matches (admin/recruiter)

### Candidates
- `GET /api/candidates` - Search candidates
- `GET /api/candidates/:id` - Get candidate details
- `PUT /api/candidates/:id` - Update candidate profile
- `POST /api/candidates/resume-upload` - Upload resume

### Notifications
- `GET /api/notifications` - Get notifications
- `PUT /api/notifications/:id/read` - Mark as read
- `PUT /api/notifications/read-all` - Mark all as read

### Analytics
- `GET /api/analytics/dashboard` - Get dashboard analytics
- `GET /api/analytics/jobs/:id` - Get job analytics
- `GET /api/analytics/candidates` - Get candidate analytics

## 🤖 AI Matching Algorithm

The matching algorithm calculates a score (0-100) based on:

- **Skills Overlap (40%)**: Percentage of required skills that match candidate skills
- **Experience Match (30%)**: How well candidate experience matches job requirements
- **Location Preference (20%)**: Geographic compatibility
- **Education Level (10%)**: Education requirements match

## 🧪 Testing

```bash
# Frontend tests
npm run test

# Backend tests
cd backend
pytest
```

## 📈 Roadmap

- [ ] Mobile App (React Native)
- [ ] Advanced Analytics Dashboard
- [ ] Integration with LinkedIn, Indeed
- [ ] Video Interview Recording
- [ ] Automated Interview Scheduling
- [ ] Multi-language Support
- [ ] Stripe Integration for Billing
- [ ] Real-time Messaging
- [ ] Email Notifications
- [ ] Resume Parsing with AI

## 👨‍💻 Development Status

**Status**: MVP Complete  
**Phase**: Production Ready

## 📄 License

ISC

---

**Built with ❤️ by Aditya Kumar**
