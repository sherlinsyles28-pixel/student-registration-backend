
from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from database import engine, SessionLocal, Base
from models import Student
from schemas import StudentCreate

# Create database tables if they do not exist
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Student Registration System")

# Allow frontend to communicate with backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Database session dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/")
def home():
    return {"message": "Student Registration System API is running"}


@app.post("/api/students", status_code=201)
def register_student(student: StudentCreate, db: Session = Depends(get_db)):
    new_student = Student(**student.model_dump())

    try:
        db.add(new_student)
        db.commit()
        db.refresh(new_student)

        return {
            "success": True,
            "message": "Student registered successfully",
            "student_id": new_student.student_id
        }

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Email or mobile number already exists"
        )


@app.get("/api/students")
def get_students(db: Session = Depends(get_db)):
    return db.query(Student).order_by(Student.student_id.desc()).all()
