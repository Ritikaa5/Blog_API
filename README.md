# Blog API - FastAPI & PostgreSQL

A RESTful backend API for managing blog posts and user
authentication, built using FastAPI, PostgreSQL, and
SQLAlchemy.

## Features

- User registration and login
- JWT-based authentication
- Password hashing
- Create, Read, Update and Delete (CRUD) operations
- Blog post search and pagination
- API rate limiting
- Request validation using Pydantic
- Interactive API documentation using Swagger UI

## Tech Stack

- Language: Python
- Framework: FastAPI
- Database: PostgreSQL
- ORM: SQLAlchemy
- Authentication: JWT and OAuth2
- Data Validation: Pydantic
- Server: Uvicorn
- Version Control: Git and GitHub

## Project Structure

Blog_API/
├── main.py          # API endpoints and application logic
├── auth.py          # Authentication and JWT handling
├── database.py      # Database connection
├── models.py        # SQLAlchemy database models
├── schemas.py       # Pydantic validation schemas
├── .gitignore
└── README.md

## Application Workflow

1. The client sends an HTTP request to the FastAPI server.
2. Pydantic validates the incoming request data.
3. JWT authentication verifies protected requests.
4. SQLAlchemy interacts with the PostgreSQL database.
5. The API returns a structured JSON response.

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/Ritikaa5/Blog_API.git
cd Blog_API
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 3. Install dependencies

Install the required Python packages, including FastAPI,
Uvicorn, SQLAlchemy, PostgreSQL driver, and authentication
dependencies.

### 4. Configure PostgreSQL

Create a PostgreSQL database and configure the database
connection in database.py.

Keep database credentials and JWT secrets private.

### 5. Run the application

```bash
uvicorn main:app --reload
```

## API Documentation

Swagger UI:
http://127.0.0.1:8000/docs

ReDoc:
http://127.0.0.1:8000/redoc

## Key Learnings

- REST API development
- Backend application architecture
- Database integration using ORM
- Authentication and authorization
- Request and response validation
- API testing and debugging

## Future Improvements

- Docker containerization
- Automated API testing
- Role-based access control
- Cloud deployment
- CI/CD pipeline integration

## Author

Ritika Singh Rajput

B.Tech - Data Science

GitHub: https://github.com/Ritikaa5
