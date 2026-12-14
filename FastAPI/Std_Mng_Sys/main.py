
# --------------------------------------------------
# Q1. CREATE FASTAPI APPLICATION
# Student Management System using CRUD Operations
# --------------------------------------------------

# Import FastAPI to create the application
from fastapi import FastAPI, HTTPException

# Import BaseModel to create student data models
from pydantic import BaseModel

# Import Optional to allow optional fields
from typing import Optional

# Create FastAPI application
app = FastAPI()

# --------------------------------------------------
# DEFINE STUDENT MODEL
# --------------------------------------------------

# Create a class to define student details
class Student(BaseModel):

    # Student name
    name: str

    # Student age
    age: int

    # Student course
    course: str

    # Student marks
    marks: float


# --------------------------------------------------
# STORE STUDENT RECORDS
# --------------------------------------------------

# Create an empty dictionary to store students
students = {}

# Create a variable to generate student IDs
student_id_counter = 1


# --------------------------------------------------
# Q2. CREATE API - ADD STUDENT
# HTTP METHOD: POST
# ENDPOINT: /students
# --------------------------------------------------

# Define POST API to add a new student
@app.post("/students")

# Create function to add student details
def add_student(student: Student):

    # Access global student ID counter
    global student_id_counter

    # Generate a new student ID
    new_id = student_id_counter

    # Store student details in dictionary
    students[new_id] = {
        "id": new_id,
        "name": student.name,
        "age": student.age,
        "course": student.course,
        "marks": student.marks
    }

    # Increase student ID for next record
    student_id_counter += 1

    # Return success message in JSON format
    return {
        "message": "Student added successfully",
        "student": students[new_id]
    }


# --------------------------------------------------
# Q3. CREATE API - GET ALL STUDENTS
# HTTP METHOD: GET
# ENDPOINT: /students
# --------------------------------------------------

# Define GET API to fetch all students
@app.get("/students")

# Create function to display all students
def get_all_students():

    # Return all student records
    return {
        "students": list(students.values())
    }


# --------------------------------------------------
# Q4. CREATE API - GET STUDENT BY ID
# HTTP METHOD: GET
# ENDPOINT: /students/{id}
# --------------------------------------------------

# Define GET API to fetch student using ID
@app.get("/students/{id}")

# Create function to search student by ID
def get_student(id: int):

    # Check whether student ID exists
    if id not in students:

        # Return 404 error if student not found
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    # Return particular student details
    return students[id]


# --------------------------------------------------
# Q5. CREATE API - UPDATE STUDENT
# HTTP METHOD: PUT
# ENDPOINT: /students/{id}
# --------------------------------------------------

# Create a model for updating student details
class StudentUpdate(BaseModel):

    # Updated student name
    name: str

    # Updated student age
    age: int

    # Updated student course
    course: str


# Define PUT API to update student details
@app.put("/students/{id}")

# Create function to update student
def update_student(id: int, student: StudentUpdate):

    # Check whether student ID exists
    if id not in students:

        # Return 404 error if student not found
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    # Update student name
    students[id]["name"] = student.name

    # Update student age
    students[id]["age"] = student.age

    # Update student course
    students[id]["course"] = student.course

    # Return updated student details
    return {
        "message": "Student updated successfully",
        "student": students[id]
    }


# --------------------------------------------------
# Q6. CREATE API - DELETE STUDENT
# HTTP METHOD: DELETE
# ENDPOINT: /students/{id}
# --------------------------------------------------

# Define DELETE API to remove student
@app.delete("/students/{id}")

# Create function to delete student
def delete_student(id: int):

    # Check whether student ID exists
    if id not in students:

        # Return 404 error if student not found
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    # Delete student record from dictionary
    del students[id]

    # Return successful deletion message
    return {
        "message": "Student deleted successfully"
    }
