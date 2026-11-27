# Student Registration System – Backend

A backend API for managing student registrations, developed using **FastAPI** and **PostgreSQL**.

## Technologies Used
- Python
- FastAPI
- PostgreSQL
- SQLAlchemy
- Pydantic

## Features
- Register new students
- Retrieve registered students
- Validate student information
- Prevent duplicate email addresses and mobile numbers
- Store student records in PostgreSQL
- Interactive API documentation using Swagger UI

## Project Structure
```text
backend/
├── main.py
├── database.py
├── models.py
├── schemas.py
├── requirements.txt
├── .env.example
└── .gitignore
```

## Setup Instructions

1. Clone the repository.
2. Create and activate a Python virtual environment.
3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Create a `.env` file using `.env.example` and configure your PostgreSQL database URL.
5. Start the server:

```bash
uvicorn main:app --reload
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Check API status |
| POST | `/api/students` | Register a student |
| GET | `/api/students` | Retrieve students |

## API Documentation

After starting the server, visit:

`http://127.0.0.1:8000/docs`

## Author
Sherlin S R
