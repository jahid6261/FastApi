from fastapi import FastAPI, Depends, HTTPException, status,Response
from pydantic import BaseModel
from sqlalchemy.orm import Session

from . import models
from .database import engine, get_db


app = FastAPI()

models.Base.metadata.create_all(bind=engine)

class Course(BaseModel):
    name: str
    instructor: str
    duration: float
    website:str
        
        
        
        
    
    

"get api all data dehkhabe"

@app.get("/coursealchemy")
def course(db: Session = Depends(get_db)):
    course = db.query(models.Courses).all()
    return {"Course":course}

"id dore get api"
@app.get("/coursealchemy/{id}")
def get_course(id: int, db: Session = Depends(get_db)):
    course = db.query(models.Courses).filter(models.Courses.id == id).first()

    if not course:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Course with id {id} was not found"
        )

    return course


"update api "
@app.put("/aiquest_course/{id}", status_code=status.HTTP_200_OK)
def update_aquest_course(
    id: int,
    updated_course: Course,
    db: Session = Depends(get_db)
):
    course_query = db.query(models.Courses).filter(models.Courses.id == id)
    course = course_query.first()

    if not course:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Course with id {id} does not exist")

    update_data = updated_course.model_dump()
    update_data["website"]=str(update_data["website"])
    course_query.update(update_data, synchronize_session=False)
    db.commit()
    db.refresh(course)

    return {"course_detail": course}


"delete api "
@app.delete("/aiquest_course_delete/{id}",status_code=status.HTTP_204_NO_CONTENT)
def delete_aiquest_course(id:int,db:Session=Depends(get_db)):
    course_quary= db.query(models.Courses).filter(models.Courses.id==id)
    course = course_quary.first()
    
    if not course:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"course with id:{id} does not exits")
    course_quary.delete(synchronize_session=False)
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)
        

"inser data post api"
@app.post("/courses", status_code=201)
def create_course(course: Course, db: Session = Depends(get_db)):
    new_course = models.Courses(
        name=course.name,
        instructor=course.instructor,
        duration=course.duration,
        website=str(course.website)
    )

    db.add(new_course)
    db.commit()
    db.refresh(new_course)

    return {"course": new_course}
