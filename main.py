
from fastapi import FastAPI, Request, Depends, HTTPException, Query
from fastapi.responses import JSONResponse
from fastapi.security import OAuth2PasswordRequestForm

from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from slowapi import Limiter
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded

from database import engine, SessionLocal

import models
import schemas

from auth import (
    token_create,
    verify_token,
    hash_password,
    verify_password
)


# Create database tables if they do not exist
models.Base.metadata.create_all(bind=engine)


# Create FastAPI application
app = FastAPI(
    title="Blog API",
    description="RESTful Blog API with JWT Authentication",
    version="2.0.0"
)


# ---------------- RATE LIMITER SETUP ----------------

# Count requests based on client IP address
limiter = Limiter(key_func=get_remote_address)

app.state.limiter = limiter


# Handle rate limit errors
@app.exception_handler(RateLimitExceeded)
def rate_limit_handler(
    request: Request,
    exc: RateLimitExceeded
):
    return JSONResponse(
        status_code=429,
        content={
            "detail": "Too many requests. Please try again later."
        }
    )


# ---------------- DATABASE DEPENDENCY ----------------

# Provide database session to API endpoints
def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        # Close session after request completion
        db.close()


# ---------------- HOME API ----------------

@app.get("/")
def home():

    return {
        "message": "Blog API Started"
    }


# ---------------- USER REGISTRATION API ----------------

@app.post(
    "/register",
    response_model=schemas.UserResponse,
    status_code=201
)
@limiter.limit("5/minute")
def register(
    request: Request,
    user: schemas.UserCreate,
    db: Session = Depends(get_db)
):

    # Check if username already exists
    existing_user = db.query(models.User).filter(
        models.User.username == user.username
    ).first()

    if existing_user:
        raise HTTPException(
            status_code=409,
            detail="Username already exists"
        )

    # Hash password using bcrypt
    hashed = hash_password(user.password)

    # Create new user object
    new_user = models.User(
        username=user.username,
        hashed_password=hashed
    )

    # Add user to database session
    db.add(new_user)

    try:
        # Save user permanently in PostgreSQL
        db.commit()

    except IntegrityError:
        db.rollback()

        raise HTTPException(
            status_code=409,
            detail="Username already exists"
        )

    # Refresh database-generated values
    db.refresh(new_user)

    # Return user without exposing password
    return new_user


# ---------------- LOGIN API ----------------

@app.post("/login")
@limiter.limit("5/minute")
def login(
    request: Request,
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):

    # Find user using username
    user = db.query(models.User).filter(
        models.User.username == form_data.username
    ).first()

    # Verify username and password
    if not user or not verify_password(
        form_data.password,
        user.hashed_password
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid username or password",
            headers={
                "WWW-Authenticate": "Bearer"
            }
        )

    # Generate JWT token after successful login
    access_token = token_create({
        "sub": user.username
    })

    # Return token to client
    return {
        "access_token": access_token,
        "token_type": "bearer"
    }


# ---------------- CREATE BLOG ----------------

# Protected API: valid JWT token required
@app.post(
    "/blogs",
    response_model=schemas.BlogResponse,
    status_code=201
)
def create_blog(
    blog: schemas.BlogCreate,
    db: Session = Depends(get_db),
    user: dict = Depends(verify_token)
):

    # Create new blog object
    new_blog = models.Blog(
        title=blog.title,
        content=blog.content
    )

    # Add blog to database session
    db.add(new_blog)

    # Save blog permanently
    db.commit()

    # Refresh generated values such as ID
    db.refresh(new_blog)

    return new_blog


# ---------------- PAGINATION + SEARCH ----------------

@app.get("/blogs")
def get_blogs(
    page: int = Query(default=1, ge=1),
    limit: int = Query(default=5, ge=1, le=100),
    search: str = Query(default=""),
    db: Session = Depends(get_db)
):

    # Create database query
    query = db.query(models.Blog)

    # Search blogs by title or content
    if search.strip():

        keyword = f"%{search.strip()}%"

        query = query.filter(
            (models.Blog.title.ilike(keyword)) |
            (models.Blog.content.ilike(keyword))
        )

    # Count matching blogs
    total = query.count()

    # Calculate how many blogs to skip
    offset = (page - 1) * limit

    # Apply ordering and pagination
    blogs = (
        query
        .order_by(models.Blog.id)
        .offset(offset)
        .limit(limit)
        .all()
    )

    # Return blogs with pagination metadata
    return {
        "page": page,
        "limit": limit,
        "total": total,
        "data": blogs
    }


# ---------------- READ ONE BLOG ----------------

@app.get(
    "/blogs/{id}",
    response_model=schemas.BlogResponse
)
def get_blog(
    id: int,
    db: Session = Depends(get_db)
):

    # Find blog by ID
    blog = db.query(models.Blog).filter(
        models.Blog.id == id
    ).first()

    # Handle blog not found
    if not blog:

        raise HTTPException(
            status_code=404,
            detail="Blog not found"
        )

    return blog


# ---------------- UPDATE BLOG ----------------

# Protected API: valid JWT token required
@app.put(
    "/blogs/{id}",
    response_model=schemas.BlogResponse
)
def update_blog(
    id: int,
    blog: schemas.BlogCreate,
    db: Session = Depends(get_db),
    user: dict = Depends(verify_token)
):

    # Find existing blog
    existing_blog = db.query(models.Blog).filter(
        models.Blog.id == id
    ).first()

    # Handle blog not found
    if not existing_blog:

        raise HTTPException(
            status_code=404,
            detail="Blog not found"
        )

    # Update blog title and content
    existing_blog.title = blog.title
    existing_blog.content = blog.content

    # Save changes in database
    db.commit()

    # Refresh updated values
    db.refresh(existing_blog)

    return existing_blog


# ---------------- DELETE BLOG ----------------

# Protected API: valid JWT token required
@app.delete("/blogs/{id}")
def delete_blog(
    id: int,
    db: Session = Depends(get_db),
    user: dict = Depends(verify_token)
):

    # Find blog by ID
    blog = db.query(models.Blog).filter(
        models.Blog.id == id
    ).first()

    # Handle blog not found
    if not blog:

        raise HTTPException(
            status_code=404,
            detail="Blog not found"
        )

    # Delete blog from database
    db.delete(blog)

    # Save deletion
    db.commit()

    return {
        "message": "Blog deleted successfully"
    }


# ---------------- RATE LIMITING API ----------------

# Maximum 5 requests per minute per IP address
@app.get("/data")
@limiter.limit("5/minute")
def get_data(request: Request):

    return {
        "message": "Success"
    }
