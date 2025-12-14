from fastapi import FastAPI

app = FastAPI()

@app.get("/course")

def studymart():
    return {"course": "django backend api depelopment "}

@app.get("/django/api")
def django():
    return {"type": "basic to advenced api"}