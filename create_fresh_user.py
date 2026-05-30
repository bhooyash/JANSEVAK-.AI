"""
Create a completely fresh user with unique credentials
"""
import requests
import random

BASE_URL = "http://localhost:8001"

# Generate unique credentials
random_num = random.randint(1000, 9999)
user_data = {
    "name": "Fresh User",
    "email": f"user{random_num}@example.com",
    "phone": f"+1234567{random_num}",
    "password": "Password123!"
}

print("Creating a fresh user with unique credentials...")
print(f"Email: {user_data['email']}")
print(f"Phone: {user_data['phone']}")
print(f"Password: {user_data['password']}")
print()

try:
    response = requests.post(
        f"{BASE_URL}/api/auth/register",
        json=user_data
    )
    
    print(f"Status: {response.status_code}")
    
    if response.status_code in [200, 201]:
        data = response.json()
        print("✅ User created successfully!")
        print()
        print("=" * 50)
        print("LOGIN CREDENTIALS FOR THE WEBSITE:")
        print("=" * 50)
        print(f"Email: {user_data['email']}")
        print(f"Password: {user_data['password']}")
        print("=" * 50)
        print()
        print("Go to http://localhost:3000 and login with these credentials!")
    else:
        print(f"❌ Error: {response.text}")
        
except Exception as e:
    print(f"❌ Error: {str(e)}")
