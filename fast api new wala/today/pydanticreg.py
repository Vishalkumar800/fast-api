from fastapi import FastAPI
from pydantic import BaseModel,Field,field_validator
from typing import Optional , List , Annotated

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
