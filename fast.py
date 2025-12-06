from fastapi import FastAPI
from pydantic import BaseModel
app=FastAPI()
class Task(BaseModel):
    name:str
    description:Optional{str}=None

    @app.get("/tasks")
    def get_tasks();
    task=Task(name="dfdfsdfshgs")
    return("data":task)
    