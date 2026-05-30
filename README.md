<<<<<<< HEAD
# 🏙️ Community Issue Reporting Platform

A modern, full-stack web application for reporting and tracking civic issues in your community. Built with React, FastAPI, PostgreSQL, and Redis.

## ✨ Features

- 🔐 **Secure Authentication** - Email/password login with JWT tokens
- 📝 **Issue Reporting** - Report community issues with photos and location
- 🗺️ **Interactive Map** - Browse all reported issues by category
- 📊 **Personal Dashboard** - Track your submitted issues
- 🎨 **Beautiful UI** - Modern gradient design with smooth animations
- ⚡ **Real-time Updates** - Live issue status tracking
- 🔒 **Protected Routes** - Secure access to authenticated features

## 🚀 Quick Start

### Prerequisites
- Docker Desktop (running)
- Node.js 18+ and npm

### 1. Start Backend Services
```bash
docker-compose -f docker-compose-minimal.yml up
```

This starts:
- PostgreSQL database (port 5432)
- Redis cache (port 6379)
- FastAPI backend (port 8000)

### 2. Start Frontend
```bash
cd frontend
npm install
npm run dev
```

Frontend runs on: http://localhost:3000

## 🌐 Access the Application

Open your browser and navigate to:
- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs

## 📱 Using the Platform

### 1. Create an Account
- Click "Sign Up" on the homepage
- Fill in your name, email, phone, and password
- You'll be automatically logged in

### 2. Report an Issue
- Click "Report Issue" in the navigation
- Fill in the issue details:
  - Title and description
  - Category (infrastructure, sanitation, safety, etc.)
  - Location
  - Optional: Upload a photo
- Submit to create the issue

### 3. View Issues
- **Dashboard**: See all your reported issues
- **Map**: Browse all public issues with category filters
- Issues show status (pending, in progress, resolved) and priority

## 🏗️ Project Structure

```
├── backend/                 # FastAPI backend
│   ├── api/                # API endpoints
│   ├── models/             # Database models
│   ├── services/           # Business logic
│   └── main-minimal.py     # Application entry point
├── frontend/               # React frontend
│   ├── src/
│   │   ├── App.tsx        # Main application with all pages
│   │   ├── main.tsx       # React entry point
│   │   └── index.css      # Global styles
│   └── index.html         # HTML template
└── docker-compose-minimal.yml  # Docker services
```

## 🎨 Pages

1. **Home** - Landing page with features showcase
2. **Login** - User authentication
3. **Register** - New account creation
4. **Dashboard** - Personal issue management
5. **Report Issue** - Submit new community issues
6. **Map** - Browse all public issues

## 🔧 API Endpoints

### Authentication
- `POST /api/auth/register` - Create new account
- `POST /api/auth/login` - User login

### Issues
- `POST /api/issues/create` - Create new issue (authenticated)
- `GET /api/issues/my-issues` - Get user's issues (authenticated)
- `GET /api/issues/public` - Get all public issues

## 🛠️ Technology Stack

### Frontend
- React 18 with TypeScript
- Vite for fast development
- Hash-based routing
- Inline styles for simplicity

### Backend
- FastAPI (Python)
- SQLAlchemy ORM
- PostgreSQL database
- Redis for caching
- JWT authentication
- Bcrypt password hashing

### Infrastructure
- Docker & Docker Compose
- PostgreSQL 15
- Redis 7

## 📊 Database Schema

### Users Table
- id, name, email, phone, password_hash
- created_at, updated_at

### Issues Table
- id, title, description, category
- location, latitude, longitude
- status, priority, severity
- user_id (foreign key)
- created_at, updated_at

## 🔐 Security Features

- Password hashing with bcrypt
- JWT token authentication
- Protected API routes
- CORS configuration
- Rate limiting
- Input validation

## 🎯 Issue Categories

- Infrastructure (roads, bridges, buildings)
- Sanitation (waste, cleanliness)
- Safety (lighting, hazards)
- Environment (pollution, green spaces)
- Utilities (water, electricity)
- Other

## 📈 Issue Status Flow

1. **Pending** - Newly reported
2. **In Progress** - Being addressed
3. **Resolved** - Issue fixed
4. **Closed** - Completed and verified

## 🚦 Priority Levels

- **Low** - Minor issues
- **Medium** - Standard issues
- **High** - Important issues
- **Critical** - Emergency issues

## 🔄 Development

### Backend Development
```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements-minimal.txt
uvicorn main-minimal:app --reload
```

### Frontend Development
```bash
cd frontend
npm install
npm run dev
```

### Database Migrations
```bash
cd backend
alembic upgrade head
```

## 📝 Environment Variables

### Backend (.env)
```
DATABASE_URL=postgresql://user:password@localhost:5432/community_db
REDIS_URL=redis://localhost:6379
JWT_SECRET_KEY=your-secret-key
```

### Frontend (.env)
```
VITE_API_URL=http://localhost:8000
```

## 🐛 Troubleshooting

### Frontend shows blank page
1. Clear Vite cache: `rm -rf frontend/node_modules/.vite`
2. Restart dev server: `npm run dev`
3. Hard refresh browser: Ctrl+Shift+R

### Backend not connecting
1. Ensure Docker Desktop is running
2. Check containers: `docker ps`
3. View logs: `docker-compose -f docker-compose-minimal.yml logs`

### Database connection errors
1. Verify PostgreSQL is running: `docker ps | grep postgres`
2. Check connection string in backend
3. Restart containers: `docker-compose -f docker-compose-minimal.yml restart`

## 📄 License

MIT License - feel free to use this project for learning or production.

## 🤝 Contributing

Contributions welcome! Please feel free to submit a Pull Request.

## 📧 Support

For issues or questions, please open an issue on GitHub.

---

Built with ❤️ for better communities
=======
# Apex-algorithm-repo
Codes and other importans sources to our best ideas
>>>>>>> b8382d7996d949e191cfddfa9256ccf08e5f6c2b
