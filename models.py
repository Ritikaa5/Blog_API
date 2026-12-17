
from sqlalchemy import Column, Integer, String, Text
from database import Base


# Existing Blog table
class Blog(Base):
    __tablename__ = "blogs"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    content = Column(Text)


# New User table
class User(Base):
    __tablename__ = "users"

    # Unique ID for every user
    id = Column(Integer, primary_key=True, index=True)

    # Unique username for login
    username = Column(String, unique=True, index=True, nullable=False)

    # Store hashed password instead of plain password
    hashed_password = Column(String, nullable=False)
