from fastapi import FastAPI , HTTPException , Query
import json

app = FastAPI()

@app.get("/")
def home():
    return {"message":"Hello I am Vishal"}

@app.get("/show")
def show():
    return load_data()

def load_data():
    with open("students.json","r") as file:
        return json.load(file)

@app.get("/show/{id}")
def get_students(id:str):
    data = load_data()

    if id not in data:
        raise HTTPException(
            status_code=404,
            detail=f"Student with id {id} Not Found"
        )

    return data[id]

@app.get("/filter")
def student_filter(course:str = Query(default=None, examples=["Python"])):
    data = load_data()
    filtered_Items = {}

    if course == None:
        return data
    for id, value in data.items():
        if value["course"].lower() == course.lower():
            filtered_Items[id] = value
    return filtered_Items

SORT_FIELDS = ["age","marks"]
SORT_ORDER = ["asc","desc"]

@app.get("/sort")
def sort_students(
    sorted_by:str = Query(None,description="Here you can enter course , age" , examples=["age"]),
    order:str = Query(None, description="Here you need to define the order", examples=["asc, desc"])
):

    if sorted_by not in SORT_FIELDS:
        raise HTTPException(
            status_code=404,
            detail=f"{sorted_by} Invalid fields choose from {SORT_FIELDS}"
        )

    if order not in SORT_ORDER:
        raise HTTPException(
            status_code=404,
            detail=f"{order} Invalid Order Choose from {SORT_ORDER}"
        )
    
    data = load_data()
    list = []

    for id ,info in data.items():
        info["id"] = id
        list.append(info)

    rev = (order == "desc")

    sorted_students = sorted(list,key=lambda s:s[sorted_by] ,reverse=rev)
    return sorted_students

@app.get("/paginate")
def pagination(
    page:int =  Query(1, ge=1,examples=["Enter the page number like 1 or 2"]),
    limit:int =  Query(2, ge=1, le=100, examples=["Enter the number greater than 1 or less than 101"])
):

    data = load_data()
    students = []

    for id,info in data.items():
        info["id"] = id
        students.append(info)

    start = (page -1) * limit
    end = start + limit

    pageination_students = students[start:end]
    length = len(students)

    return {
        "page":page,
        "limit":limit,
        "length" : length,
        "data" : pageination_students
    }