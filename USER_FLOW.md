# AI Job Portal SaaS - User Flow

## 🎯 Application Flow Overview

### **LANDING PAGE** (http://localhost:3000)
- **Purpose**: First impression, marketing, conversion
- **Features**:
  - Hero section with value proposition
  - Feature showcase (AI Matching, Real-time Updates, Analytics)
  - Call-to-action buttons
  - Navigation to Login/Register

**User Actions**:
- Click "Get Started" → Goes to Register
- Click "Login" → Goes to Login
- Click "Sign In" → Goes to Login

---

## 🔐 AUTHENTICATION FLOW

### **1. REGISTRATION** (/register)
- **User selects role**: Candidate or Recruiter
- **Fills form**: Name, Email, Password
- **After registration**: Redirected to Login

### **2. LOGIN** (/login)
- **Options**:
  - Email/Password login
  - OAuth: Google, LinkedIn
- **After login**: Redirected to Dashboard

### **3. FORGOT PASSWORD** (/forgot-password)
- User enters email
- Receives password reset link (mock for demo)

---

## 👤 CANDIDATE FLOW

### **DASHBOARD** (/dashboard)
- **Overview**:
  - Total Applications count
  - Job Matches count
  - Average Match Score
  - Application status breakdown (charts)
- **Quick Actions**:
  - Browse Jobs
  - View Applications
  - View Matches

### **JOBS PAGE** (/jobs)
- **Features**:
  - Search bar (keywords)
  - Location filter
  - Job listings with:
    - Job title
    - Company location
    - Salary range
    - Job type
    - Description preview
- **Actions**:
  - Click "View Details" → Job Detail Page
  - Click "Post New Job" (if recruiter)

### **JOB DETAIL PAGE** (/jobs/[id])
- **Shows**:
  - Full job description
  - Requirements list
  - Salary range
  - Location & remote status
  - Company info
- **Action**: "Apply Now" button → Creates application

### **APPLICATIONS PAGE** (/applications)
- **Shows**: List of all applications
- **For each application**:
  - Job title
  - Application date
  - Status badge (Applied, Screening, Interview, Offer, Hired, Rejected)
- **Status Pipeline**: Applied → Screening → Interview → Offer → Hired

### **MATCHES PAGE** (/matches)
- **Shows**: AI-generated job matches
- **For each match**:
  - Job title
  - Match score (0-100%)
  - Match date
  - Color-coded score (Green: 80%+, Yellow: 60-79%, Red: <60%)
- **Action**: Click to view job details

---

## 🏢 RECRUITER FLOW

### **DASHBOARD** (/dashboard)
- **Overview**:
  - Total Applications
  - Active Job Postings
  - Total Matches
  - Application status breakdown
- **Quick Actions**:
  - Post New Job
  - View All Jobs
  - Browse Candidates

### **POST JOB** (/jobs/new)
- **Form fields**:
  - Job Title
  - Description
  - Requirements (one per line)
  - Location
  - Remote option
  - Salary range (min/max)
  - Job type (Full-time, Part-time, Contract, Internship)
- **Action**: Submit → Job created and listed

### **JOBS PAGE** (/jobs)
- Same as candidate view
- Additional: "Post New Job" button

### **CANDIDATES PAGE** (/candidates)
- **Features**:
  - Search candidates
  - Filter by skills, location, experience
- **Shows for each candidate**:
  - Experience years
  - Location
  - Skills list
  - Profile link

### **APPLICATIONS PAGE** (/applications)
- **Shows**: All applications for recruiter's jobs
- **Actions**:
  - View application details
  - Update status (Screening, Interview, Offer, Hired, Rejected)

### **ANALYTICS PAGE** (/analytics)
- **Metrics**:
  - Total Applications
  - Active Jobs
  - Total Matches
  - Average Match Score
- **Charts**:
  - Applications by Status (Bar chart)
  - Status Distribution (Pie chart)

---

## 🔄 COMPLETE USER JOURNEY

### **CANDIDATE JOURNEY:**
```
Landing Page
    ↓
Register/Login
    ↓
Dashboard (see overview)
    ↓
Browse Jobs → View Job Details → Apply
    ↓
View Matches (AI recommendations)
    ↓
Track Applications → See Status Updates
```

### **RECRUITER JOURNEY:**
```
Landing Page
    ↓
Register/Login
    ↓
Dashboard (see metrics)
    ↓
Post New Job
    ↓
View Applications → Update Status
    ↓
Browse Candidates → Search/Filter
    ↓
View Analytics → See Performance Metrics
```

---

## 🎨 KEY FEATURES BY PAGE

### **Landing Page**
- Marketing content
- Feature highlights
- Call-to-action

### **Dashboard**
- Analytics cards
- Charts and graphs
- Quick navigation

### **Jobs**
- Search and filter
- Job cards
- Responsive grid

### **Applications**
- Status tracking
- Timeline view
- Status badges

### **Matches**
- AI match scores
- Color-coded indicators
- Job recommendations

### **Analytics**
- Data visualization
- Performance metrics
- Export capabilities (future)

---

## 🔗 NAVIGATION STRUCTURE

```
/ (Landing)
├── /login
├── /register
├── /forgot-password
└── /dashboard (Protected)
    ├── /dashboard (Overview)
    ├── /jobs
    │   ├── /jobs (List)
    │   ├── /jobs/[id] (Detail)
    │   └── /jobs/new (Create - Recruiter only)
    ├── /applications
    ├── /matches (Candidate)
    ├── /candidates (Recruiter)
    └── /analytics (Recruiter)
```

---

## 🎯 USER ROLES & PERMISSIONS

### **CANDIDATE**
- ✅ Browse jobs
- ✅ Apply to jobs
- ✅ View matches
- ✅ Track applications
- ❌ Post jobs
- ❌ View candidates
- ❌ Access analytics

### **RECRUITER**
- ✅ Post jobs
- ✅ View applications
- ✅ Update application status
- ✅ Browse candidates
- ✅ View analytics
- ❌ Apply to jobs
- ❌ View matches

### **ADMIN** (Future)
- ✅ All permissions
- ✅ User management
- ✅ Platform analytics

---

## 📱 RESPONSIVE DESIGN

All pages are mobile-responsive:
- Mobile: Single column, stacked layout
- Tablet: 2-column grid
- Desktop: 3-4 column grid, sidebar navigation

---

## 🚀 QUICK START FOR TESTING

1. **Start at**: http://localhost:3000
2. **Click "Get Started"** → Register as Candidate or Recruiter
3. **Explore**:
   - Dashboard
   - Jobs page
   - Applications
   - Matches (if candidate)
   - Analytics (if recruiter)

All pages show **mock data** for portfolio demonstration!

