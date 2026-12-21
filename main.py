from fastapi import FastAPI
from database import get_applications, add_application
from pydantic import BaseModel
app = FastAPI()

class Application(BaseModel):
    company: str
    role: str
    status: str
    applied_on: str


@app.get("/")
def home():
    return {"message": "Welcome to my Job Application Tracker"}

@app.get("/applications")
def read_applications():
    return get_applications()

@app.post("/applications", status_code=201)
def create_application(application: Application):
    add_application(
        application.company,
        application.role,
        application.status,
        application.applied_on
    )

    return {"message": "Application added successfully"}