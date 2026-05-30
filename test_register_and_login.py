import requests
import json

base_url = 'http://localhost:8001/api/auth'

# Register a new user
register_data = {
    'name': 'Test User',
    'email': 'testuser@example.com',
    'phone': '+919999999999',
    'password': 'test123'
}

print("1. Registering new user...")
print(f"Data: {json.dumps(register_data, indent=2)}")

try:
    response = requests.post(f'{base_url}/register', json=register_data)
    print(f"Status: {response.status_code}")
    if response.status_code == 201:
        print("✓ Registration successful!")
        result = response.json()
        print(f"User ID: {result['user']['id']}")
        print(f"Access Token: {result['access_token'][:50]}...")
    else:
        print(f"✗ Registration failed: {response.json()}")
except Exception as e:
    print(f"✗ Error: {e}")

print("\n2. Logging in with new user...")
login_data = {
    'email': 'testuser@example.com',
    'password': 'test123'
}

try:
    response = requests.post(f'{base_url}/login', json=login_data)
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        print("✓ Login successful!")
        result = response.json()
        print(f"User: {result['user']['name']}")
        print(f"Access Token: {result['access_token'][:50]}...")
    else:
        print(f"✗ Login failed: {response.json()}")
except Exception as e:
    print(f"✗ Error: {e}")
