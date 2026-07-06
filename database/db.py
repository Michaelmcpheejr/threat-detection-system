from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
import os

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://threat_user:threat_password@localhost:5432/threats_db")

engine = create_engine(DATABASE_URL, echo=False, pool_pre_ping=True, pool_size=20, max_overflow=40)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
