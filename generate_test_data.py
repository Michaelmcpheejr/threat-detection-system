from datetime import datetime, timedelta
import random
from sqlalchemy.orm import Session
from models.event import Event
from models.user import User
from database.db import SessionLocal

def generate_test_data():
    db = SessionLocal()
    
    try:
        # Create users
        print("Creating users...")
        users_data = [
            ('john.doe', 'john@company.com'),
            ('jane.smith', 'jane@company.com'),
            ('admin.user', 'admin@company.com'),
        ]
        
        users = []
        for username, email in users_data:
            user = User(username=username, email=email, role='user')
            db.add(user)
            users.append(user)
        
        db.commit()
        print(f"Created {len(users)} users")
        
        # Refresh to get IDs
        db.refresh(users[0])
        db.refresh(users[1])
        db.refresh(users[2])
        
        # Create events
        print("Creating events...")
        locations = ['New York', 'London', 'Tokyo']
        now = datetime.utcnow()
        
        # Brute force events for user 1
        for i in range(6):
            event = Event(
                user_id=users[0].id,
                event_type='login_failed',
                timestamp=now - timedelta(minutes=2-i),
                source_ip='192.168.1.100',
                location=locations[0],
                success=False
            )
            db.add(event)
        
        db.commit()
        print("Created events")
        
        # Count what we created
        user_count = db.query(User).count()
        event_count = db.query(Event).count()
        
        print(f"\nSUCCESS!")
        print(f"  Users: {user_count}")
        print(f"  Events: {event_count}")
        
    except Exception as e:
        print(f"ERROR: {str(e)}")
        import traceback
        traceback.print_exc()
    finally:
        db.close()

if __name__ == "__main__":
    generate_test_data()
