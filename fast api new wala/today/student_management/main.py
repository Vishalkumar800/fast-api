from fastapi import FastAPI,HTTPException,Path
from pydantic import BaseModel,EmailStr,Field
from typing import Annotated
from fastapi.middleware.cors import CORSMiddleware
import json

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_headers=["*"],
    allow_methods=["*"]
)

Age = Annotated[
    int,Field(gt=0,lt=100)
]

Marks = Annotated[
    int,Field(ge=0,le=100)
]

class Student(BaseModel):
    id:str
    name:str
    age:Age
    course:str
    marks:Marks
    email:EmailStr

class StudentUpdate(BaseModel):
    name:str |None =  None
    age:Age | None =  None
    course:str | None = None
    marks:Marks | None =  None
    email:EmailStr | None = None



def load_data():
    with open("C:/Users/Vishal/Desktop/fast-api/fast api new wala/today/students.json", "r") as file:
        data = json.load(file)

    return data

def save_data(data):
    with open("C:/Users/Vishal/Desktop/fast-api/fast api new wala/today/students.json", "w") as file:
        json.dump(data,file,indent=4)

@app.get("/")
def home():
    data = load_data()
    return {
        "message":"All data of students",
        "data": data
    }

@app.put("/create")
def create(student : Student ):
    data = load_data()

    if student.id in data:
        raise HTTPException(
            status_code= 409,
            detail="ID Already Exists"
        )

    # update_data = student_data.model_dump(
    #     exclude_unset=True
    # )

    # data[id] = update_data

    data[student.id] = student.model_dump(
        exclude={"id"}
    )

    save_data(data)
    return {
        "message":"Data Added Successsfully"
    }


    

@app.get("/read/{id}")
def readStudent(id:str=Path(... , description="You need to pass here id which student you want to acess", examples=["S001","S002","etc"])):
    data = load_data()

    for key ,value in data.items():
        if key == id:
            return value
    raise HTTPException(
        status_code=404,
        detail="Not found"
    )

@app.put("/update/{id}")
def update_data(id:str,update_data:StudentUpdate):
    data = load_data()

    if id not in data:
        raise HTTPException(
            status_code=404,
            detail=f"student with {id} not Found"
        )

    dict_data = update_data.model_dump(
        exclude_unset=True
    )

    # for key,value in dict_data.items():
    #     data[id][key] = value

    data[id].update(dict_data)

    save_data(data=data)

    return {
        "message":"Data Updated Successfully"
    }

@app.delete("/delete/{id}")
def delete_student(id:str):
    data = load_data()


    if id not in data:
        raise HTTPException(
            status_code=404,
            detail=f"Detail not found id {id}"
        )

    data.pop(id)
    save_data(data)

