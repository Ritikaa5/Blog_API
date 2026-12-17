# Blog API – FastAPI & PostgreSQL

A RESTful Blog API built using FastAPI, PostgreSQL and SQLAlchemy, featuring secure user registration, bcrypt password hashing, JWT authentication and protected CRUD operations.

## Features

- User registration and login
- bcrypt password hashing
- JWT authentication with 30-minute token expiration
- Create, read, update and delete blogs
- Authentication-protected write operations
- Pagination and keyword-based search
- API rate limiting
- Pydantic data validation
- Environment-based credential configuration
- Interactive Swagger API documentation

## Tech Stack

- Python
- FastAPI
- PostgreSQL
- SQLAlchemy
- Pydantic
- bcrypt
- JWT
- SlowAPI
- Uvicorn
- Git and GitHub

## API Endpoints

| Method | Endpoint | Authentication |
|---|---|---|
| POST | /register | No |
| POST | /login | No |
| POST | /blogs | Yes |
| GET | /blogs | No |
| GET | /blogs/{id} | No |
| PUT | /blogs/{id} | Yes |
| DELETE | /blogs/{id} | Yes |

## Installation

Clone the repository:

```bash
git clone https://github.com/Ritikaa5/Blog_API.git
cd Blog_API
```

Create a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a PostgreSQL database named `blogdb`.

Configure environment variables in PowerShell:

```powershell
$pw = Read-Host "PostgreSQL password" -AsSecureString
$encoded = [uri]::EscapeDataString([System.Net.NetworkCredential]::new("", $pw).Password)
$env:DATABASE_URL = "postgresql://postgres:${encoded}@localhost:5432/blogdb"
$env:JWT_SECRET_KEY = (python -c "import secrets; print(secrets.token_hex(32))")
```

Start the server:

```bash
python -m uvicorn main:app --reload
```

## API Documentation

Swagger UI: http://127.0.0.1:8000/docs

## Project Structure

```text
Blog_API/
├── main.py
├── auth.py
├── database.py
├── models.py
├── schemas.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Authentication Workflow

1. Register a new user.
2. Hash the password using bcrypt.
3. Store the hashed password in PostgreSQL.
4. Verify credentials during login.
5. Generate a JWT access token.
6. Validate the token before allowing protected operations.

## Testing

The following scenarios were manually verified:

- Successful user registration
- Successful login
- Rejection of incorrect passwords
- Authenticated blog creation
- Rejection of unauthenticated requests
- bcrypt password hash storage
- PostgreSQL connection using environment variables

## Future Improvements

- Blog ownership-based authorization
- Role-based access control
- Automated API testing
- Docker containerization
- Cloud deployment
- CI/CD pipeline integration

## Author

**Ritika Singh Rajput**

B.Tech – Data Science

GitHub: https://github.com/Ritikaa5