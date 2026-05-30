import requests
import json

url = 'http://localhost:8001/api/auth/login'
data = {
    'email': 'ameeshsharma28@gmail.com',
    'password': '123456'
}

print(f"Testing login at: {url}")
print(f"Data: {json.dumps(data, indent=2)}")

try:
    response = requests.post(url, json=data)
    print(f"\nStatus Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    
    if response.status_code == 200:
        print("\n✓ LOGIN SUCCESSFUL!")
    else:
        print("\n✗ LOGIN FAILED!")
except Exception as e:
    print(f"\n✗ ERROR: {e}")
