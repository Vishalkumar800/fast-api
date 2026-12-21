from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional , List 

app = FastAPI()

app.get("/")
def home():
    return {
        "message":"Welcome"
    }

class Student(BaseModel):
    name:str
    age:int
    email:str
    phone:Optional[str] = None
    course:str = "MCA"

@app.post("/regsiter")
def StudentReg(user:Student):
    return {
        "message":"User Registered Successfully",
        "name":user.name,
        "age":user.age,
        "email":user.email,
        "phone":user.phone,
        "course":user.course
    }