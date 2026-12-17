
import os
import bcrypt

from jose import jwt, JWTError
from datetime import datetime, timedelta, timezone
from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer


# JWT configuration
SECRET_KEY = os.environ["JWT_SECRET_KEY"]

ALGORITHM = "HS256"

ACCESS_TOKEN_EXPIRE_MINUTES = 30

oauth2_schema = OAuth2PasswordBearer(tokenUrl="login")


# NEW: Password hashing function
def hash_password(password: str):

    # Convert password into bytes
    password_bytes = password.encode("utf-8")

    # Generate a random salt
    salt = bcrypt.gensalt()

    # Generate password hash
    hashed = bcrypt.hashpw(password_bytes, salt)

    # Convert bytes into string for database storage
    return hashed.decode("utf-8")


# NEW: Password verification function
def verify_password(password: str, hashed_password: str):

    try:
        return bcrypt.checkpw(
            password.encode("utf-8"),
            hashed_password.encode("utf-8")
        )
    except ValueError:
        return False


# Existing JWT token creation function
def token_create(data: dict):

    to_encode = data.copy()

    expire = datetime.now(timezone.utc) + timedelta(
        minutes=ACCESS_TOKEN_EXPIRE_MINUTES
    )

    to_encode.update({"exp": expire})

    return jwt.encode(
        to_encode,
        SECRET_KEY,
        algorithm=ALGORITHM
    )


# Existing JWT token verification function
def verify_token(token: str = Depends(oauth2_schema)):

    try:
        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )

        return payload

    except JWTError:
        raise HTTPException(
            status_code=401,
            detail="Invalid token",
            headers={"WWW-Authenticate": "Bearer"}
        )
