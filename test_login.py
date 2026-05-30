"""
Test login to verify credentials and create a new user if needed
"""
import requests
import json

BASE_URL = "http://localhost:8001"

# First, try to register a new user
print("Creating a fresh test user...")
register_data = {
    "name": "Test User",
    "email": "test@example.com",
    "phone": "+1234567890",
    "password": "Test123!"
}

try:
    response = requests.post(
        f"{BASE_URL}/api/auth/register",
        json=register_data
    )
    
    print(f"Register Status: {response.status_code}")
    print(f"Response: {response.text}")
    print()
    
    if response.status_code in [200, 201]:
        print("✅ New user created successfully!")
        print()
        print("Login credentials:")
        print(f"  Email: {register_data['email']}")
        print(f"  Password: {register_data['password']}")
    elif response.status_code == 400:
        print("ℹ️  User might already exist, trying to login...")
        
        # Try to login with the credentials
        login_data = {
            "email": register_data['email'],
            "password": register_data['password']
        }
        
        login_response = requests.post(
            f"{BASE_URL}/api/auth/login",
            json=login_data
        )
        
        print(f"Login Status: {login_response.status_code}")
        print(f"Response: {login_response.text}")
        
        if login_response.status_code == 200:
            print()
            print("✅ Login successful!")
            print()
            print("Use these credentials:")
            print(f"  Email: {register_data['email']}")
            print(f"  Password: {register_data['password']}")
        else:
            print()
            print("❌ Login failed. Let's try the demo user...")
            
            # Try demo user
            demo_login = {
                "email": "demo@example.com",
                "password": "Demo123!"
            }
            
            demo_response = requests.post(
                f"{BASE_URL}/api/auth/login",
                json=demo_login
            )
            
            print(f"Demo Login Status: {demo_response.status_code}")
            print(f"Response: {demo_response.text}")
            
except Exception as e:
    print(f"❌ Error: {str(e)}")
