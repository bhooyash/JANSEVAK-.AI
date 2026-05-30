# 🚀 START HERE - Quick Launch Guide

## Step 1: Double-Click `start.bat`

That's it! The script will automatically:
- ✅ Start the backend server
- ✅ Start the frontend server  
- ✅ Open your browser to http://localhost:5173

---

## Step 2: Explore the Website

### For Regular Users:

1. **Create an Account**
   - Click "Sign Up" in the navigation
   - Fill in your details
   - You'll be logged in automatically

2. **Report an Issue**
   - Click "Report Issue" in navigation
   - Choose a category
   - Add description (type, speak, or upload photo)
   - Submit!

3. **View the Map**
   - Click "Map" to see all community issues
   - Click markers for details
   - Filter by category

4. **Chat with AI**
   - Look for the chat bubble (bottom-right)
   - Ask questions about reporting issues
   - Get instant help

### For Admins:

1. **Access Admin Panel**
   - Click "Admin" in navigation
   - Enter email: `admin@example.com`
   - Enter OTP: `123456`

2. **Explore Admin Features**
   - **Dashboard Tab**: View analytics and statistics
   - **Issues Tab**: Manage all reported issues
   - **Contact Authorities Tab**: Email local departments
   - **AI Assistant Tab**: Get AI help for admin tasks

---

## 🎯 Quick Test Scenarios

### Scenario 1: Report a Pothole
1. Login/Register
2. Go to "Report Issue"
3. Title: "Large pothole on Main Street"
4. Category: "infrastructure"
5. Description: "Deep pothole causing traffic issues"
6. Location: "Main Street, near City Hall"
7. Upload a photo (optional)
8. Submit!

### Scenario 2: Use Voice Recording
1. Go to "Report Issue"
2. Click the 🎤 "Record Voice" button
3. Allow microphone access
4. Speak your issue description
5. Click "Stop Recording"
6. Your speech is converted to text!

### Scenario 3: Admin - Contact Authorities
1. Login as admin
2. Go to "Contact Authorities" tab
3. Select "Municipal Corporation"
4. Review the pre-filled email template
5. Click "Send Email" (opens your email client)

---

## 📱 What You'll See

### Home Page
```
┌─────────────────────────────────────────┐
│  Community Issue Reporter               │
│  [Map] [Login] [Admin] [Sign Up]       │
├─────────────────────────────────────────┤
│                                         │
│   Community Issue Reporter              │
│   Report and track civic issues         │
│                                         │
│   [Get Started]  [View Map]            │
│                                         │
│   📸 Multi-Modal  🤖 AI-Powered        │
│   📊 Real-Time Tracking                │
│                                         │
└─────────────────────────────────────────┘
```

### Report Issue Page
```
┌─────────────────────────────────────────┐
│  Report New Issue                       │
├─────────────────────────────────────────┤
│  Issue Title: [________________]        │
│  Category: [infrastructure ▼]           │
│  Description:                           │
│  [_____________________________]        │
│  [_____________________________]        │
│                                         │
│  [🎤 Record Voice] ● Listening...      │
│                                         │
│  Location: [________________]           │
│  Upload Photo: [Choose File]            │
│                                         │
│  [Submit Issue]                         │
└─────────────────────────────────────────┘
```

### Admin Dashboard
```
┌─────────────────────────────────────────┐
│  Admin Dashboard                        │
│  [Dashboard] [Issues] [Contact] [AI]   │
├─────────────────────────────────────────┤
│  📊 Total Issues: 156                   │
│  ⏳ Pending: 23                         │
│  ✅ Resolved: 98                        │
│  🚨 Critical: 5                         │
│                                         │
│  Recent Issues:                         │
│  • Pothole on Main St [High]           │
│  • Broken streetlight [Medium]         │
│  • Garbage overflow [Critical]         │
└─────────────────────────────────────────┘
```

---

## 🎨 Features to Try

### 1. Voice Recording (Free!)
- No API keys needed
- Works in Chrome, Edge, Safari
- Real-time speech-to-text
- Multiple languages supported

### 2. AI Photo Classification
- Upload any civic issue photo
- AI detects category automatically
- Confidence score provided
- Manual review if needed

### 3. Interactive Map
- See all issues on map
- Color-coded by category
- Click for details
- Filter by category

### 4. AI Chat Assistant
- Available to all logged-in users
- Answers questions about:
  - How to report issues
  - Issue categories
  - Status tracking
  - Platform features

### 5. Admin Tools
- Analytics dashboard
- Issue management
- Authority contact system
- AI decision support

---

## ⚡ Pro Tips

1. **Voice works best in Chrome** - Best speech recognition support
2. **Use photos for faster classification** - AI auto-detects category
3. **Add GPS coordinates for accuracy** - Optional but helpful
4. **Check the map before reporting** - Avoid duplicates
5. **Admin panel has AI assistant** - Get help with decisions

---

## 🔧 If Something Goes Wrong

### Backend won't start?
```cmd
cd backend
pip install -r requirements.txt
python -m uvicorn main-minimal:app --host 0.0.0.0 --port 8001 --reload
```

### Frontend won't start?
```cmd
cd frontend
npm install
npm run dev
```

### Can't access the website?
- Check if both servers are running
- Try http://localhost:5173 directly
- Clear browser cache
- Check firewall settings

---

## 📚 More Information

- `WEBSITE_IS_READY.md` - Complete feature guide
- `RUN_WEBSITE.md` - Detailed running instructions
- `QUICK_START_ADMIN.md` - Admin panel guide
- `ADMIN_PANEL_COMPLETE.md` - Full admin documentation

---

## 🎉 Ready to Go!

**Just double-click `start.bat` and you're live!**

The website will open automatically at http://localhost:5173

Enjoy your AI-powered community issue reporting platform! 🚀
