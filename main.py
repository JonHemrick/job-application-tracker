from fastapi import FastAPI
from database import get_applications
app = FastAPI()

@app.get("/")
def home():
    return {"message": "Welcome to my Job Application Tracker"}

@app.get("/applications")
def read_applications():
    return get_applications()