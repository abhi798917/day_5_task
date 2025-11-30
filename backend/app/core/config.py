import os

class Settings:
    PROJECT_NAME: str = "My FastAPI Project"
    DATABASE_URL: str = os.getenv(
    "DATABASE_URL",
    "postgresql://postgres:vinay123@localhost:5432/day_5_db"
)

    JWT_SECRET: str = os.getenv("JWT_SECRET", "SUPER_SECRET_KEY")
    JWT_ALGORITHM: str = "HS256"

settings = Settings()
