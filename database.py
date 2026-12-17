import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Read database URL from environment variable
DATABASE_URL = os.environ["DATABASE_URL"]

# Create database connection engine
engine = create_engine(DATABASE_URL)

# Create database sessions
SessionLocal = sessionmaker(bind=engine)

# Base class for database models
Base = declarative_base()