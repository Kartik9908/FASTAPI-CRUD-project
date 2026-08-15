from fastapi import FastAPI
from pydantic import BaseModel
from uuid import uuid4
from typing import Optional

app = FastAPI()

Database = []

class TADDSTUDENT(BaseModel):
    name : str
    age : int 
    email: str
    grade : str

class TStudentUpdate(BaseModel):
    name : str
    age : int 
    email: str
    grade : str


# CREATE 
@app.post('/addStudents')
def AddStudent(student:TADDSTUDENT):
    id = str(uuid4())

    student = {
        "id":id,
        "name":student.name,
        "age":student.age,
        "email":student.email,
        "grade":student.grade
    }

    print(student)
    Database.append(student)
    return {
        "message" : "student added successfully",
        "student" : student
    }


# READ
@app.get('/getAllStudent')
def GetAllStudents():
    return Database


@app.get('/getStudentById/{id}')
def GetStudentById(id:str):
    for std in Database:
        if std['id'] == id:
            return std
    return {
        "message":"user not found"
    }



@app.put('/updateStudent/{student_id}')
def UpdateStudent(student_id:str, student: TStudentUpdate):
    for std in Database:
        if std['id'] == student_id:
            std['name'] = student.name
            std['age'] = student.age
            std['email'] = student.email
            std['grade']= student.grade
            return {
                "message": "student updated successfully",
                "student" : std
            }
    return {
        "message": "data not found"
    }


@app.delete('/deleteStudent/{id}')
def DeleteStudent(id:str):
    for std in Database:
        if std['id'] == id:
            Database.remove(std)
            return {
                "message":"student deleted Successfully"
            }
    return {
        "message":"data not found"
    }




