from fastapi import FastAPI,HTTPException
from fastapi.responses import JSONResponse
from pydantic import BaseModel
import json


app = FastAPI()

class student(BaseModel):
    id : str
    Name : str
    course : str
    marks : float


def read_data():
        with open ("students.json","r") as f:
            data =  json.load(f)
            return data


def write_data(data):
    with open ("students.json","w") as w:
        json.dump(data,w,indent=4)



@app.get("/")
def Response():
   return {"message":"Welcome to Student API"}



@app.get("/allstudents/")
def students_data():
     data=read_data()
     return data




@app.get("/students/{id}")
def read_student(student_id : str):
    data=read_data()
    if data["id"] == student_id:
          return data
    else: 
       return JSONResponse (status_code="400",content="Not Found !!!!")
     



@app.post("/students")
def create_student(students :student):
     data=read_data()
     if data["id"] == students["id"]:
               return JSONResponse(status_code="500" ,content ="Id alresy exist !!!!")
          
     write_data[students]
     return JSONResponse(status_code="200" ,content ="student created  !!!!")


@app.delete("/students/{id}")
def delete_data(student_id = str):
     data=read_data()
     if data["id"]== student_id:
          data
          