from fastapi import FastAPI
from app.db import engine, Base

app = FastAPI(title="RAG PDF Chat")

# this actually creates the tables
Base.metadata.create_all(bind=engine)

# to simply check if everything is working
@app.get("/")
def read_root():
    return {"message": "RAG backend is running"}
