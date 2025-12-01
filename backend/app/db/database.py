from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from app.core.config import settings

# Base class for all our ORM models
Base = declarative_base()

# Database URL coming from Render / local .env
SQLALCHEMY_DATABASE_URL = settings.DATABASE_URL

# Create engine
engine = create_engine(SQLALCHEMY_DATABASE_URL)

# Create DB session generator
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Dependency used in routes
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
