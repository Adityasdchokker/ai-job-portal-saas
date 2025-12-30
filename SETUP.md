# Setup Guide

## Quick Start

### 1. Prerequisites

Ensure you have the following installed:
- Node.js 18+ and npm
- Python 3.10+
- PostgreSQL 15+ (or use Docker)
- Redis (or use Docker)

### 2. Clone and Install

```bash
# Install frontend dependencies
npm install

# Install backend dependencies
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Database Setup

#### Option A: Using Docker (Recommended)

```bash
docker-compose -f infrastructure/docker-compose.yml up -d
```

This will start:
- PostgreSQL on port 5432
- Redis on port 6379
- Elasticsearch on port 9200
- RabbitMQ on ports 5672 and 15672

#### Option B: Manual Setup

```bash
# Create database
createdb jobportal

# Run migrations
psql jobportal < database/migrations/001_initial_schema.sql
```

### 4. Environment Variables

Create a `.env` file in the root directory:

```env
# Frontend
NEXT_PUBLIC_API_URL=http://localhost:8000
NEXTAUTH_URL=http://localhost:3000
NEXTAUTH_SECRET=your-secret-key-here-change-in-production

# Database
DATABASE_URL=postgresql://user:password@localhost:5432/jobportal
REDIS_URL=redis://localhost:6379

# JWT
JWT_SECRET=your-jwt-secret-key-change-in-production

# OAuth (Optional)
GOOGLE_CLIENT_ID=your-google-client-id
GOOGLE_CLIENT_SECRET=your-google-client-secret
LINKEDIN_CLIENT_ID=your-linkedin-client-id
LINKEDIN_CLIENT_SECRET=your-linkedin-client-secret
```

### 5. Run the Application

#### Terminal 1: Frontend
```bash
npm run dev
```

#### Terminal 2: Backend
```bash
cd backend
source venv/bin/activate  # Windows: venv\Scripts\activate
uvicorn main:app --reload
```

### 6. Access the Application

- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- API Documentation: http://localhost:8000/docs
- RabbitMQ Management: http://localhost:15672 (admin/admin)

## First Steps

1. **Register an Account**
   - Go to http://localhost:3000/register
   - Create a candidate or recruiter account

2. **For Recruiters**
   - Post a job at http://localhost:3000/jobs/new
   - View candidates at http://localhost:3000/candidates
   - Check analytics at http://localhost:3000/analytics

3. **For Candidates**
   - Browse jobs at http://localhost:3000/jobs
   - View matches at http://localhost:3000/matches
   - Track applications at http://localhost:3000/applications

## Troubleshooting

### Database Connection Issues
- Ensure PostgreSQL is running
- Check DATABASE_URL in .env file
- Verify database exists: `psql -l | grep jobportal`

### Port Already in Use
- Change ports in docker-compose.yml or
- Stop conflicting services

### Module Not Found Errors
- Run `npm install` in frontend directory
- Run `pip install -r requirements.txt` in backend directory
- Ensure virtual environment is activated

## Development Tips

1. **Database Migrations**: Use Alembic for future migrations
2. **API Testing**: Use the Swagger UI at /docs
3. **Frontend Hot Reload**: Changes auto-reload in dev mode
4. **Backend Hot Reload**: Uvicorn auto-reloads on file changes

## Production Deployment

1. Build frontend: `npm run build`
2. Set production environment variables
3. Use production database (RDS, etc.)
4. Deploy backend to EC2 or similar
5. Use reverse proxy (Nginx) for frontend
6. Enable HTTPS
7. Set up monitoring and logging

