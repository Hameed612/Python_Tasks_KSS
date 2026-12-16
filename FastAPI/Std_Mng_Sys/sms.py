# ============================================================
# 🎓 FastAPI Student Management System (CRUD) - SQLite Database Version
# ============================================================

from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel, ConfigDict
from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.orm import declarative_base
from sqlalchemy.orm import sessionmaker, Session

# ------------------------------------------------------------
# 🚀 Q1. Create FastAPI App
# ------------------------------------------------------------
app = FastAPI()

# ------------------------------------------------------------
# 🗄️ Database Configuration
# ------------------------------------------------------------
DATABASE_URL = "sqlite:///./students.db"

engine = create_engine(
    DATABASE_URL, connect_args={"check_same_thread": False}
)

SessionLocal = sessionmaker(bind=engine)

Base = declarative_base()

# ------------------------------------------------------------
# 🧱 Database Model (Table)
# ------------------------------------------------------------
class StudentDB(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String)
    age = Column(Integer)
    course = Column(String)
    marks = Column(Float)

# Create table
Base.metadata.create_all(bind=engine)

# ------------------------------------------------------------
# 🧾 Pydantic Schemas
# ------------------------------------------------------------
class Student(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    name: str
    age: int
    course: str
    marks: float


class StudentUpdate(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    name: str
    age: int
    course: str

# ------------------------------------------------------------
# 🔌 Dependency (DB Session)
# ------------------------------------------------------------
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# ------------------------------------------------------------
# 🏠 Home Route
# ------------------------------------------------------------
@app.get("/")
def home():
    return {"message": "FastAPI Student Management with SQLite DB 🚀"}

# ------------------------------------------------------------
# ✅ Q2. CREATE STUDENT
# HTTP METHOD: POST | ENDPOINT: /students
# ------------------------------------------------------------
@app.post("/students")
def add_student(student: Student, db: Session = Depends(get_db)):
    new_student = StudentDB(
        name=student.name,
        age=student.age,
        course=student.course,
        marks=student.marks
    )

    db.add(new_student)
    db.commit()
    db.refresh(new_student)

    return {"message": "Student added successfully", "student": new_student}

# ------------------------------------------------------------
# ✅ Q3. READ ALL STUDENTS
# HTTP METHOD: GET | ENDPOINT: /students
# ------------------------------------------------------------
@app.get("/students")
def get_all_students(db: Session = Depends(get_db)):
    students = db.query(StudentDB).all()
    return {"count": len(students), "students": students}

# ------------------------------------------------------------
# ✅ Q4. READ SINGLE STUDENT BY ID
# HTTP METHOD: GET | ENDPOINT: /students/{id}
# ------------------------------------------------------------
@app.get("/students/{id}")
def get_student(id: int, db: Session = Depends(get_db)):
    student = db.query(StudentDB).filter(StudentDB.id == id).first()

    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    return student

# ------------------------------------------------------------
# ✅ Q5. UPDATE STUDENT
# HTTP METHOD: PUT | ENDPOINT: /students/{id}
# ------------------------------------------------------------
@app.put("/students/{id}")
def update_student(id: int, updated: StudentUpdate, db: Session = Depends(get_db)):
    student = db.query(StudentDB).filter(StudentDB.id == id).first()

    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    student.name = updated.name
    student.age = updated.age
    student.course = updated.course

    db.commit()
    db.refresh(student)

    return {"message": "Student updated successfully", "student": student}

# ------------------------------------------------------------
# ✅ Q6. DELETE STUDENT
# HTTP METHOD: DELETE | ENDPOINT: /students/{id}
# ------------------------------------------------------------
@app.delete("/students/{id}")
def delete_student(id: int, db: Session = Depends(get_db)):
    student = db.query(StudentDB).filter(StudentDB.id == id).first()

    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    db.delete(student)
    db.commit()

    return {"message": "Student deleted successfully"}

# ------------------------------------------------------------
# ▶️ Run Server
# ------------------------------------------------------------
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)