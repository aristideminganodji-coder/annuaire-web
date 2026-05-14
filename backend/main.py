from fastapi import FastAPI
from backend.database import engine,Base

Base.metadata.create_all(bind=engine)

app=FastAPI()

@app.get("/")
def read_root():
    return {"message": "Server is runing!"}