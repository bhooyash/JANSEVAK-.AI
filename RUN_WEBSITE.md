# 🚀 Run the Community Issue Reporter Website

## Quick Start (Windows)

### Option 1: Automated Startup (Recommended)
Simply double-click `start.bat` to launch both servers automatically!

The script will:
1. ✅ Check Python and Node.js installation
2. 🔧 Start the backend server (port 8001)
3. 🎨 Start the frontend server (port 5173)
4. 🌐 Open your browser automatically

### Option 2: Manual Startup

#### Step 1: Start Backend Server
```cmd
cd backend
python -m uvicorn main-minimal:app --host 0.0.0.0 --port 8001 --reload
```

#### Step 2: Start Frontend Server (in a new terminal)
```cmd
cd frontend
npm run dev
```

#### Step 3: Open Browser
Navigate to: http://localhost:5173

---

## 🎯 Access Points

### Public User Access
- **Home Page**: http://localhost:5173
- **Login**: http://localhost:5173/#login
- **Register**: http://localhost:5173/#register
- **Map View**: http://localhost:5173/#map

### Admin Access
- **Admin Login**: http://localhost:5173/#admin-login
- **Admin Dashboard**: http://localhost:5173/#admin-dashboard

### Backend API
- **API Docs**: http://localhost:8001/docs
- **Health Check**: http://localhost:8001/health

---

## 🔑 Test Credentials

### Regular User
Create a new account via the registration page or use:
- Email: `user@example.com`
- Password: `password123`

### Admin Access
Use OTP authentication:
- Email: `admin@example.com`
- OTP: `123456` (default for testing)

---

## ✨ Key Features to Try

### 1. AI-Powered Issue Reporting
- 📸 Upload photos (AI auto-detects category)
- 🎤 Use voice recording (free local speech recognition)
- ✍️ Type descriptions (AI analyzes text)

### 2. Interactive Map
- 🗺️ View all community issues on map
- 📍 Click markers for issue details
- 🎨 Color-coded by category

### 3. AI Chat Assistant
- 💬 Click the chat bubble (bottom-right)
- 🤖 Get help with reporting issues
- 📊 Ask about categories and tracking

### 4. Admin Panel (Admin Login Required)
- 📊 View analytics dashboard
- 🚨 Manage issues and priorities
- 📧 Contact local authorities
- 🤖 AI assistant for admin tasks

---

## 🛠️ Troubleshooting

### Backend won't start?
- Check if port 8001 is available
- Ensure Python 3.8+ is installed
- Verify `.env` file exists in `backend/`

### Frontend won't start?
- Check if port 5173 is available
- Run `npm install` in `frontend/` directory
- Ensure Node.js 16+ is installed

### Can't connect to backend?
- Verify backend is running on http://localhost:8001
- Check firewall settings
- Try accessing http://localhost:8001/docs

### Voice recording not working?
- Use Chrome, Edge, or Safari (Firefox not supported)
- Allow microphone permissions
- Check browser console for errors

---

## 📦 Requirements

### Backend
- Python 3.8+
- PostgreSQL (or SQLite for development)
- Redis (optional, for caching)

### Frontend
- Node.js 16+
- npm or yarn

---

## 🎨 Features Overview

### For Citizens
✅ Multi-modal issue reporting (photo/voice/text)
✅ Real-time issue tracking
✅ Interactive community map
✅ AI-powered categorization
✅ Status notifications

### For Admins
✅ Comprehensive analytics dashboard
✅ Issue management interface
✅ Direct authority contact system
✅ AI assistant for decision support
✅ Priority escalation tools

---

## 🔗 Quick Links

- **Frontend Code**: `frontend/src/`
- **Backend Code**: `backend/`
- **Admin Components**: `frontend/src/pages/Admin*.tsx`
- **API Documentation**: http://localhost:8001/docs (when running)

---

## 💡 Tips

1. **First Time Setup**: Run `npm install` in frontend directory
2. **Database**: Backend uses SQLite by default (no setup needed)
3. **AI Models**: Models download automatically on first use
4. **Admin Panel**: Access via "Admin" link in navigation
5. **Voice Feature**: Works best in Chrome browser

---

## 🆘 Need Help?

Check these files for more information:
- `QUICK_START_ADMIN.md` - Admin panel guide
- `ADMIN_PANEL_COMPLETE.md` - Admin features documentation
- `backend/API_ENDPOINTS_SUMMARY.md` - API reference

---

**Enjoy your AI-powered community issue reporting platform! 🎉**
