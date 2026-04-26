import os

from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def root():
    return {"message": "Windows dev works!", "os": os.name}
