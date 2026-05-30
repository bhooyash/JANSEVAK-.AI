"""
Create a demo user for testing the Community Issue Reporting Platform
"""
import requests
import json

# API endpoint
BASE_URL = "http://localhost:8001"

# Demo user credentials
demo_user = {
    "email": "demo@example.com",
    "password": "Demo123!",
    "name": "Demo User",
    "phone": "+1234567890"
}

def create_user():
    """Create a demo user account"""
    print("Creating demo user...")
    print(f"Email: {demo_user['email']}")
    print(f"Password: {demo_user['password']}")
    print()
    
    try:
        # Register the user
        response = requests.post(
            f"{BASE_URL}/api/auth/register",
            json=demo_user
        )
        
        if response.status_code == 200:
            print("✅ Demo user created successfully!")
            print()
            print("Login credentials:")
            print(f"  Email: {demo_user['email']}")
            print(f"  Password: {demo_user['password']}")
            print()
            print("You can now login at: http://localhost:3000")
            return True
        elif response.status_code == 400:
            error = response.json()
            detail = error.get("detail", {})
            if isinstance(detail, dict):
                error_msg = detail.get("message", "Unknown error")
                if "already registered" in error_msg.lower():
                    print("ℹ️  Demo user already exists!")
                    print()
                    print("Login credentials:")
                    print(f"  Email: {demo_user['email']}")
                    print(f"  Password: {demo_user['password']}")
                    print()
                    print("You can login at: http://localhost:3000")
                    return True
                else:
                    print(f"❌ Error: {error_msg}")
                    return False
            else:
                print(f"❌ Error: {detail}")
                return False
        else:
            print(f"❌ Error: {response.status_code}")
            print(response.text)
            return False
            
    except requests.exceptions.ConnectionError:
        print("❌ Error: Cannot connect to the backend server")
        print("Make sure the backend is running on http://localhost:8001")
        return False
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return False

if __name__ == "__main__":
    create_user()
