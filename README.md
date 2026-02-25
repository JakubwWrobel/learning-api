# Learning REST API

A simple REST API built with FastAPI for learning purposes.

## Features

- User registration and authentication (JWT)
- CRUD operations on items
- Filtering and pagination
- Input validation
- API documentation (Swagger UI)

## Tech Stack

- **Python** 3.14
- **FastAPI** - Web framework
- **UVicorn** - ASGI server
- **Pydantic** - Data validation
- **python-jose** - JWT authentication
- **passlib** - Password hashing

## Installation

```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate  # Linux/Mac
# or
venv\Scripts\activate  # Windows

# Install dependencies
pip install -r requirements.txt
```

## Running the Server

```bash
uvicorn main:app --reload
```

The API will be available at: **http://localhost:8000**

## API Documentation

Interactive API documentation (Swagger UI):
- **http://localhost:8000/docs**

ReDoc documentation:
- **http://localhost:8000/redoc**

## Endpoints

### Authentication

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/auth/register` | Register a new user |
| POST | `/auth/token` | Login and get JWT token |
| GET | `/auth/me` | Get current user info |

### Items (requires authentication)

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/items/` | Create a new item |
| GET | `/items/` | Get all items (with pagination/filtering) |
| GET | `/items/{id}` | Get a single item |
| PUT | `/items/{id}` | Update an item |
| DELETE | `/items/{id}` | Delete an item |

### Debug Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/debug/users` | View all stored users |
| GET | `/debug/items` | View all stored items |

### Other

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Root endpoint |
| GET | `/health` | Health check |

## Usage Examples

### Register a user

```bash
curl -X POST http://localhost:8000/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "email": "test@example.com",
    "username": "testuser",
    "password": "password123"
  }'
```

### Login

```bash
curl -X POST http://localhost:8000/auth/token \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=testuser&password=password123"
```

Response:
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

### Create an item

```bash
curl -X POST http://localhost:8000/items/ \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "My first item",
    "description": "Some description"
  }'
```

### Get all items (with pagination)

```bash
curl "http://localhost:8000/items/?skip=0&limit=10" \
  -H "Authorization: Bearer YOUR_TOKEN"
```

### Search items

```bash
curl "http://localhost:8000/items/?search=keyword" \
  -H "Authorization: Bearer YOUR_TOKEN"
```

## Data Storage

This API uses **in-memory storage** - data is stored in RAM and lost when the server stops. For production use, add a database (SQLite, PostgreSQL, etc.).

## Project Structure

```
learning-api/
├── main.py           # FastAPI application entry point
├── models.py         # Pydantic models (data schemas)
├── auth.py           # Authentication logic and storage
├── routers/          # API route handlers
│   ├── __init__.py
│   ├── auth.py      # Authentication endpoints
│   └── items.py     # Item CRUD endpoints
├── requirements.txt # Python dependencies
└── README.md        # This file
```

## License

MIT
