
from pydantic import BaseModel, Field, field_validator


# Existing blog input schema
class BlogCreate(BaseModel):
    title: str
    content: str


# Existing blog response schema
class BlogResponse(BaseModel):
    id: int
    title: str
    content: str

    class Config:
        from_attributes = True


# New user registration schema
class UserCreate(BaseModel):
    username: str = Field(min_length=3, max_length=50)
    password: str = Field(min_length=8)

    @field_validator("password")
    @classmethod
    def validate_password(cls, value: str) -> str:
        if len(value.encode("utf-8")) > 72:
            raise ValueError("Password must not exceed 72 bytes")
        return value


# New user login schema
class UserLogin(BaseModel):
    username: str
    password: str


# New user response schema
class UserResponse(BaseModel):
    id: int
    username: str

    class Config:
        from_attributes = True
