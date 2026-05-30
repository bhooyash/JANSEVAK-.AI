#!/usr/bin/env python3
"""
Script to create a sample community issue for testing
"""
import requests
import json

BASE_URL = "http://localhost:8000"

# Sample user data
user_data = {
    "name": "John Doe",
    "email": "john.doe@example.com",
    "phone": "+1234567890",
    "password": "password123"
}

# Sample issue data
issue_data = {
    "title": "Broken Street Light on Main Street",
    "description": "The street light at the corner of Main Street and Oak Avenue has been non-functional for the past week. This creates a safety hazard for pedestrians and drivers, especially during evening hours. The area is poorly lit and has seen increased incidents of minor accidents.",
    "category": "safety",
    "location": "Corner of Main Street and Oak Avenue",
    "latitude": "40.7128",
    "longitude": "-74.0060"
}

def create_sample_issue():
    print("🚀 Creating sample community issue...\n")
    
    # Step 1: Register user
    print("1️⃣ Registering user...")
    try:
        register_response = requests.post(
            f"{BASE_URL}/api/auth/register",
            json=user_data,
            headers={"Content-Type": "application/json"}
        )
        
        if register_response.status_code == 200:
            data = register_response.json()
            token = data.get("access_token")
            print(f"   ✅ User registered successfully!")
            print(f"   📧 Email: {user_data['email']}")
            print(f"   🔑 Token: {token[:20]}...\n")
        else:
            # User might already exist, try login
            print("   ℹ️  User might exist, trying login...")
            login_response = requests.post(
                f"{BASE_URL}/api/auth/login",
                json={"email": user_data["email"], "password": user_data["password"]},
                headers={"Content-Type": "application/json"}
            )
            
            if login_response.status_code == 200:
                data = login_response.json()
                token = data.get("access_token")
                print(f"   ✅ User logged in successfully!")
                print(f"   🔑 Token: {token[:20]}...\n")
            else:
                print(f"   ❌ Login failed: {login_response.text}")
                return
    
    except Exception as e:
        print(f"   ❌ Error during registration: {e}")
        return
    
    # Step 2: Create issue
    print("2️⃣ Creating community issue...")
    try:
        issue_response = requests.post(
            f"{BASE_URL}/api/issues/create",
            json=issue_data,
            headers={
                "Content-Type": "application/json",
                "Authorization": f"Bearer {token}"
            }
        )
        
        if issue_response.status_code == 200:
            issue = issue_response.json()
            print(f"   ✅ Issue created successfully!")
            print(f"\n📋 Issue Details:")
            print(f"   ID: {issue.get('id')}")
            print(f"   Title: {issue.get('title')}")
            print(f"   Category: {issue.get('category')}")
            print(f"   Status: {issue.get('status')}")
            print(f"   Priority: {issue.get('priority')}")
            print(f"   Location: {issue.get('location')}")
            print(f"\n🎉 Sample issue created successfully!")
            print(f"\n🌐 View it at: http://localhost:3000/#map")
        else:
            print(f"   ❌ Failed to create issue: {issue_response.text}")
    
    except Exception as e:
        print(f"   ❌ Error creating issue: {e}")

if __name__ == "__main__":
    create_sample_issue()
