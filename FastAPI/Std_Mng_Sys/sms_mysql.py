# ============================================================
# 🎓 FastAPI Student Management System (CRUD) - MySQL Version
# pip install fastapi uvicorn sqlalchemy pymysql
# ============================================================

from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel
from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.orm import declarative_base, sessionmaker, Session

# ------------------------------------------------------------
# 🚀 App
# ------------------------------------------------------------
app = FastAPI()

# ------------------------------------------------------------
# 🗄️ MySQL Configuration
# ------------------------------------------------------------
DATABASE_URL = "mysql+pymysql://root:root@localhost:3306/student_db"

'''
mysql+pymysql://root:root@localhost:3306/student_db
│      │         │    │    │         │    │
│      │         │    │    │         │    └── Database name
│      │         │    │    │         └────── Port
│      │         │    │    └──────────────── Hostname
│      │         │    └───────────────────── Password
│      │         └────────────────────────── Username
│      └──────────────────────────────────── Driver
└─────────────────────────────────────────── Database type
'''

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(bind=engine)

Base = declarative_base()

# ------------------------------------------------------------
# 🧱 Table Model
# ------------------------------------------------------------
class StudentDB(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String(255))
    age = Column(Integer)
    course = Column(String(255))
    marks = Column(Float)

# Create table
Base.metadata.create_all(bind=engine)

# ------------------------------------------------------------
# 🧾 Schemas (Pydantic)
# ------------------------------------------------------------

# Used to add a new student
class Student(BaseModel):
    name: str
    age: int
    course: str
    marks: float


# Used to update student details
class StudentUpdate(BaseModel):
    name: str
    age: int
    course: str


# ------------------------------------------------------------
# 🔌 DB Dependency
# ------------------------------------------------------------
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# ------------------------------------------------------------
# 🏠 Home
# ------------------------------------------------------------
@app.get("/")
def home():
    return {"message": "FastAPI + MySQL Student Management 🎓"}

# ------------------------------------------------------------
# ✅ CREATE - ADD STUDENT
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
# ✅ READ ALL - GET ALL STUDENTS
# HTTP METHOD: GET | ENDPOINT: /students
# ------------------------------------------------------------
@app.get("/students")
def get_all_students(db: Session = Depends(get_db)):
    students = db.query(StudentDB).all()
    return {"count": len(students), "students": students}

# ------------------------------------------------------------
# ✅ READ ONE - GET STUDENT BY ID
# HTTP METHOD: GET | ENDPOINT: /students/{id}
# ------------------------------------------------------------
@app.get("/students/{id}")
def get_student(id: int, db: Session = Depends(get_db)):
    student = db.query(StudentDB).filter(StudentDB.id == id).first()

    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    return student

# ------------------------------------------------------------
# ✅ UPDATE - UPDATE STUDENT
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
# ✅ DELETE - DELETE STUDENT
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
