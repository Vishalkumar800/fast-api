from pydantic import field_validator , BaseModel
from fastapi import FastAPI

app = FastAPI()

class Student(BaseModel):
    name : str

    @field_validator("name")
    @classmethod
    def validateName(cls,value):
        if len(value) < 3 :
            raise ValueError("Name cannot be less than 3 letter")

        return value

class Password(BaseModel):
    password:str

    @field_validator("password")
    @classmethod
    def passwordValidator(cls,value):
        if not any(ch.isupper() for ch in value):
            raise ValueError("UpperCase letter required")

        if not any(ch.islower() for ch in value):
            raise ValueError("LowerCase letter required")

        if not any(ch.isdigit() for ch in value):
            raise ValueError("Digit is required")

        if not any(ch in "!@#$%^&*_" for ch in value):
            raise ValueError("Special character required")

        if any(ch.isspace() for ch in value):
            raise ValueError("Whitespace is not allowed")

        return value


@app.post("/student")
def home(student:Student):
    return {
        "messsage":"Student Name",
        "name":student.name
    }

@app.post("/password")
def password(password:Password):
    return {
        "message":"password",
        "pass":password.password
    }


class profile(BaseModel):
    name:str
    age:int
    marks:float

p = profile(
    name="Vishal",
    age = 19,
    marks =20.0
)

print(p.model_dump())