from fastapi import FastAPI,Depends,HTTPException
from fastapi.middleware.cors import CORSMiddleware
from model import students

from database import session,engine
import database_model 
from sqlalchemy.orm import Session



database_model.Base.metadata.create_all(bind=engine)
 
app=FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # later restrict in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def greet():
    return "Welcome to the page"

def get_db():
    db=session()
    try:
        yield db
    finally:
        db.close()    


@app.get("/students")
def student_list(db:Session=Depends(get_db)):
    db_stud=db.query(database_model.students).all()
    return db_stud


@app.get("/students/{id}")
def get_studbyid(id:int,db:Session=Depends(get_db)):
    db_stud=db.query(database_model.students).filter(database_model.students.id==id).first()
    if db_stud:
        return db_stud
    else:
        return f"No id match here :{id}"
@app.post("/students")  
def add_students(newstudent: students, db: Session = Depends(get_db)):

   
    existing_student = db.query(database_model.students)\
                         .filter(database_model.students.id == newstudent.id)\
                         .first()

    if existing_student:
        raise HTTPException(
            status_code=400,
            detail=f"Student with id {newstudent.id} already exists"
        )

   
    db_student = database_model.students(
        id=newstudent.id,
        name=newstudent.name,
        parent=newstudent.parent,
        parent_no=newstudent.parent_no
    )

    db.add(db_student)
    db.commit()
    db.refresh(db_student)

    return {
        "message": "Student added successfully",
        "student": db_student
    }

@app.put("/students/{id}")
def update_detail(id: int, student1: students, db: Session = Depends(get_db)):

    db_student = db.query(database_model.students)\
                   .filter(database_model.students.id == id)\
                   .first()

    if not db_student:
        raise HTTPException(status_code=404, detail="Student not found")


    db_student.name = student1.name
    db_student.parent = student1.parent
    db_student.parent_no = student1.parent_no

    db.commit()
    db.refresh(db_student)

    return {
        "message": "Student updated successfully",
        "student": db_student
    }
@app.delete("/students/{id}")
def del_stud(id: int, db: Session = Depends(get_db)):

    db_student = db.query(database_model.students)\
                   .filter(database_model.students.id == id)\
                   .first()

    if not db_student:
        raise HTTPException(status_code=404, detail="Student not found")

    db.delete(db_student)
    db.commit()

    return {"message": "Student deleted successfully"}