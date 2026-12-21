from fastapi import FastAPI, HTTPException
from database import get_applications, add_application, update_status
from pydantic import BaseModel
app = FastAPI()

class Application(BaseModel):
    company: str
    role: str
    status: str
    applied_on: str


class StatusUpdate(BaseModel):
    status: str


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

@app.patch("/applications/{application_id}")
def change_status(application_id: int, update: StatusUpdate):
    rows_updated = update_status(application_id, update.status)
    
    if rows_updated == 0:
        raise HTTPException(
            status_code=404,
            detail = "Application not found"
        )
    return {"message": "Application updated successfully"}