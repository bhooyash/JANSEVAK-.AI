"""
Create a test user in the database
"""
import sys
sys.path.insert(0, 'backend')

from sqlalchemy.orm import Session
from core.database import SessionLocal, engine
from models.user import User
from datetime import datetime
import bcrypt
import uuid

def hash_password(password: str) -> str:
    """Hash a password using bcrypt"""
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password.encode('utf-8'), salt)
    return hashed.decode('utf-8')

def create_test_user():
    db = SessionLocal()
    try:
        # Check if user already exists
        existing_user = db.query(User).filter(User.email == 'ameeshsharma28@gmail.com').first()
        if existing_user:
            print(f"✓ User already exists: {existing_user.email}")
            return
        
        # Create test user
        test_user = User(
            id=uuid.uuid4(),
            name="Ameesh Sharma",
            email="ameeshsharma28@gmail.com",
            phone_number="+1234567890",
            phone_country_code="+1",
            password_hash=hash_password("123456"),
            role="CITIZEN",
            is_active=True,
            trust_score=1.0,
            created_at=datetime.utcnow(),
            last_login=datetime.utcnow(),
            email_enabled=True,
            sms_enabled=True,
            push_enabled=True
        )
        
        db.add(test_user)
        db.commit()
        db.refresh(test_user)
        
        print(f"✓ Test user created successfully!")
        print(f"  Email: {test_user.email}")
        print(f"  Password: 123456")
        print(f"  Name: {test_user.name}")
        
    except Exception as e:
        print(f"✗ Error creating user: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    create_test_user()
