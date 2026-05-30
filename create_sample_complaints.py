"""
Create sample complaints/issues for the Community Issue Reporting Platform
"""
import requests
import json

# API endpoint
BASE_URL = "http://localhost:8001"

# Login credentials
LOGIN_DATA = {
    "email": "user5292@example.com",
    "password": "Password123!"
}

# Sample complaints - Indian locations
SAMPLE_ISSUES = [
    {
        "title": "Large Pothole on MG Road, Bangalore",
        "description": "There is a dangerous pothole on MG Road near Trinity Metro Station. It's about 2 feet wide and 8 inches deep. Several two-wheelers and cars have been damaged, and it's causing severe traffic congestion. This needs urgent attention before someone gets hurt.",
        "category": "infrastructure",
        "location": "MG Road, near Trinity Metro Station, Bangalore",
        "latitude": "12.9756",
        "longitude": "77.6073"
    },
    {
        "title": "Broken Streetlight in Connaught Place, Delhi",
        "description": "The streetlight at Block A, Connaught Place has been out for over two weeks. This area is very dark at night and poses a safety risk for pedestrians and shoppers. Please repair or replace it as soon as possible.",
        "category": "utilities",
        "location": "Block A, Connaught Place, New Delhi",
        "latitude": "28.6315",
        "longitude": "77.2167"
    },
    {
        "title": "Garbage Not Collected in Andheri West, Mumbai",
        "description": "Garbage collection has been missed in Andheri West residential area for the past week. The bins are overflowing near Lokhandwala Complex, and there's a terrible smell. This is attracting stray dogs and creating a health hazard for residents. We need immediate collection service.",
        "category": "sanitation",
        "location": "Lokhandwala Complex, Andheri West, Mumbai",
        "latitude": "19.1368",
        "longitude": "72.8340"
    },
    {
        "title": "Damaged Footpath Near School in Pune",
        "description": "The footpath on FC Road near Fergusson College has several broken sections with raised concrete slabs. Multiple students and elderly people have tripped and fallen. This is especially dangerous during monsoon. Urgent repair needed.",
        "category": "infrastructure",
        "location": "FC Road, near Fergusson College, Pune",
        "latitude": "18.5204",
        "longitude": "73.8567"
    },
    {
        "title": "Water Pipeline Leak in Koramangala, Bangalore",
        "description": "A water pipeline on 80 Feet Road, Koramangala is continuously leaking water. It's been going on for 5 days now, wasting thousands of liters of water and creating waterlogging on the road. Please send BWSSB team to fix it immediately.",
        "category": "utilities",
        "location": "80 Feet Road, Koramangala 4th Block, Bangalore",
        "latitude": "12.9352",
        "longitude": "77.6245"
    },
    {
        "title": "Illegal Dumping in Sector 62, Noida",
        "description": "Construction debris and household waste have been illegally dumped in the empty plot near Sector 62 Metro Station. It's creating foul odor and blocking pedestrian access. This needs to be cleaned up and the area should be monitored.",
        "category": "sanitation",
        "location": "Near Sector 62 Metro Station, Noida",
        "latitude": "28.6271",
        "longitude": "77.3656"
    },
    {
        "title": "Overgrown Trees Blocking Traffic Signs in Hyderabad",
        "description": "Trees along Banjara Hills Road No. 12 have grown so much that they're completely blocking the traffic signs and speed limit boards. This is creating a dangerous situation as drivers can't see the signs. GHMC tree trimming is urgently needed.",
        "category": "environment",
        "location": "Banjara Hills Road No. 12, Hyderabad",
        "latitude": "17.4239",
        "longitude": "78.4738"
    },
    {
        "title": "Abandoned Vehicle on Salt Lake Road, Kolkata",
        "description": "There's an abandoned Maruti car that has been parked on Salt Lake Sector V main road for over two months. It has flat tires, broken windows, and is covered in dust. It's taking up parking space and is an eyesore. Please have it towed by traffic police.",
        "category": "other",
        "location": "Sector V, Salt Lake, Kolkata",
        "latitude": "22.5726",
        "longitude": "88.4331"
    },
    {
        "title": "Broken Playground Equipment in Cubbon Park, Bangalore",
        "description": "Several pieces of equipment in the children's play area of Cubbon Park are broken. The swings have broken chains, the slide has sharp edges, and the seesaw is unstable. Children could get seriously injured. Please inspect and repair immediately.",
        "category": "safety",
        "location": "Children's Play Area, Cubbon Park, Bangalore",
        "latitude": "12.9762",
        "longitude": "77.5929"
    },
    {
        "title": "Noise Pollution from Construction in Gurgaon",
        "description": "Construction work on Golf Course Road starts at 6 AM every day, including Sundays. The noise from heavy machinery and drilling is excessive and disturbing residents' sleep in nearby apartments. Please enforce noise regulations and restrict early morning work.",
        "category": "other",
        "location": "Golf Course Road, Sector 54, Gurgaon",
        "latitude": "28.4420",
        "longitude": "77.0507"
    }
]

def create_sample_issues():
    """Create sample issues in the database"""
    
    print("🔐 Logging in...")
    # Login to get token
    try:
        login_response = requests.post(
            f"{BASE_URL}/api/auth/login",
            json=LOGIN_DATA,
            headers={"Content-Type": "application/json"}
        )
        
        if login_response.status_code != 200:
            print(f"❌ Login failed: {login_response.text}")
            return
        
        token = login_response.json()["access_token"]
        print(f"✅ Login successful! Token: {token[:20]}...")
        
    except Exception as e:
        print(f"❌ Error logging in: {str(e)}")
        return
    
    # Create issues
    headers = {
        "Authorization": f"Bearer {token}"
    }
    
    print(f"\n📝 Creating {len(SAMPLE_ISSUES)} sample issues...\n")
    
    created_count = 0
    for idx, issue in enumerate(SAMPLE_ISSUES, 1):
        try:
            response = requests.post(
                f"{BASE_URL}/api/issues/create",
                data=issue,
                headers=headers
            )
            
            if response.status_code in [200, 201]:
                created_count += 1
                issue_data = response.json()
                print(f"✅ {idx}. Created: {issue['title']}")
                print(f"   ID: {issue_data.get('id', 'N/A')} | Category: {issue['category']}")
            else:
                print(f"❌ {idx}. Failed: {issue['title']}")
                print(f"   Error: {response.text}")
                
        except Exception as e:
            print(f"❌ {idx}. Error creating issue: {str(e)}")
    
    print(f"\n🎉 Summary: Created {created_count}/{len(SAMPLE_ISSUES)} sample issues!")
    print(f"\n📊 View them at: http://localhost:3000")
    print(f"   - Dashboard: http://localhost:3000#dashboard")
    print(f"   - Map View: http://localhost:3000#map")

if __name__ == "__main__":
    print("=" * 60)
    print("  Community Issue Reporting - Sample Data Creator")
    print("=" * 60)
    print()
    create_sample_issues()
    print()
    print("=" * 60)
