# Login Guide - Community Issue Reporting Platform

## 🔐 Demo Login Credentials

You can use these credentials to login to the platform:

**Email:** `demo@example.com`  
**Password:** `Demo123!`

## 🌐 Access the Platform

1. **Open your browser** and go to: http://localhost:3000
2. **Click on "Login"** or navigate to the login page
3. **Enter the credentials** above
4. **Click "Login"** to access the platform

## 📱 What You Can Do After Login

Once logged in as a demo user, you can:

- **Report Issues**: Submit new community issues with photos and location
- **View Issues**: Browse all reported issues on the map and in list view
- **Track Issues**: Monitor the status of your reported issues
- **Comment**: Add comments and updates to issues
- **Vote**: Upvote important issues to increase their priority
- **View Analytics**: See statistics and trends about community issues

## 👥 User Roles

The demo account has the **CITIZEN** role, which allows you to:
- Report new issues
- View all public issues
- Comment on issues
- Vote on issues
- Track your own submissions

## 🔧 API Access

If you want to test the API directly:

**Base URL:** http://localhost:8001/api  
**API Documentation:** http://localhost:8001/api/docs

### Example: Login via API

```bash
curl -X POST "http://localhost:8001/api/auth/login" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "demo@example.com",
    "password": "Demo123!"
  }'
```

This will return an access token that you can use for authenticated requests.

## 🆕 Create Additional Users

To create more test users, you can:

1. Use the registration page on the website
2. Run the `create_demo_user.py` script with different credentials
3. Use the API endpoint: `POST /api/auth/register`

## 🔄 Reset Password

If you need to reset the password or create a new user, you can modify the `create_demo_user.py` script with new credentials and run it again.

## 📞 Support

If you encounter any issues logging in:
- Make sure both backend (port 8001) and frontend (port 3000) are running
- Check the browser console for any errors
- Verify the API is accessible at http://localhost:8001/api/docs
