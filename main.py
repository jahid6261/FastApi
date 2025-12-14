from fastapi import FastAPI

app = FastAPI()

@app.get("/")

def fastapi():
    return{"django" : "api"}