from fastapi import FastAPI

app = FastAPI()

@app.get("/saluta")
def home():
    return {"ciao": "classe!"}
