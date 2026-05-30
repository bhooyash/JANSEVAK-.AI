╔══════════════════════════════════════════════════════════════════╗
║                                                                  ║
║         🔧 FIX "FAILED TO CONNECT TO SERVER" ERROR 🔧           ║
║                                                                  ║
╚══════════════════════════════════════════════════════════════════╝

PROBLEM:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
When trying to login (user or admin), you see:
"Failed to connect to server"

This means the backend API is not responding.

SOLUTION - FOLLOW THESE STEPS:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

STEP 1: Close all command windows
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Close any open command prompt windows that are running servers.

STEP 2: Start backend manually
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
1. Open a NEW command prompt
2. Navigate to your project folder:
   cd C:\JanSevakAi1
3. Go to backend folder:
   cd backend
4. Start the backend:
   python -m uvicorn main-minimal:app --host 0.0.0.0 --port 8001 --reload

You should see:
   INFO:     Uvicorn running on http://0.0.0.0:8001
   INFO:     Application startup complete.

STEP 3: Start frontend in another window
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
1. Open ANOTHER command prompt
2. Navigate to your project folder:
   cd C:\JanSevakAi1
3. Go to frontend folder:
   cd frontend
4. Start the frontend:
   npm run dev

You should see:
   VITE ready in XXX ms
   Local: http://localhost:3000/

STEP 4: Test the connection
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
1. Open browser: http://localhost:3000
2. Try to login or register
3. The "Failed to connect" error should be gone!

ALTERNATIVE: Use the batch file
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Double-click: START_SERVERS.bat

This will open 2 command windows automatically.
Wait 15 seconds for both servers to start.

VERIFY BACKEND IS RUNNING:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Open in browser: http://localhost:8001/docs

You should see the FastAPI documentation page.
If you see this, the backend is working!

COMMON ISSUES:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

❌ Port 8001 already in use:
   → Kill the process: taskkill /F /IM python.exe
   → Then restart the backend

❌ Database error:
   → The backend will still start
   → You can login/register without database

❌ Module not found error:
   → Install dependencies: pip install -r requirements.txt
   → Then restart backend

❌ Frontend can't connect:
   → Make sure backend shows "Application startup complete"
   → Wait 10 seconds after starting backend
   → Refresh the browser page

WHAT SHOULD WORK NOW:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
✅ User registration
✅ User login
✅ Admin login (email: admin@example.com, password: 123456)
✅ Report issues
✅ View map
✅ Admin dashboard

ADMIN LOGIN SPECIFICALLY:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
1. Go to: http://localhost:3000
2. Click "Admin Login" button (NOT regular "Login")
3. You'll see a BLUE login page (not purple)
4. Enter: admin@example.com / 123456
5. Click "Sign In as Admin"
6. You'll see the admin dashboard with 4 tabs

The admin login page is working - it's not blank anymore!
The only issue was the backend connection.
