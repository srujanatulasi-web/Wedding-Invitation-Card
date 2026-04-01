from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse, HTMLResponse, RedirectResponse
from supabase import create_client
from pydantic import BaseModel

app = FastAPI()
db = create_client("https://kajnhfsqosyosolonsur.supabase.co","sb_publishable__C7fO36RaHklFgPGdTYFqg_sOjKHPGz")

class Student(BaseModel):
    name: str
    id : int
    roll_number: int

class UpdateStudent(BaseModel):
    name: str
    roll_number: int

@app.get("/")
def home(request: Request):
    return 'A Simple Student Management System'

@app.get("/students")
def get_students(request: Request):
    try:
        res = db.table('students').select('*').execute()
        return {"data": res.data}
    except Exception as e:
        return {"error": str(e)}

@app.get('/students/{student_id}')
def get_student_by_id(student_id: int):
    res = db.table('students').select('*').eq('id',student_id).execute()
    return {"data": res.data}

@app.post('/students/add')
def create_student(student: Student):
    try:
        data = student.model_dump()
        res =  db.table('students').insert(data).execute()
        print("RESULT:", res)
        return {"data": res.data}
    except Exception as e:
        print("ERROR:", e)
        return{"error": str(e)}
               
@app.delete('/students/delete/{student_id}')
async def delete_student(student_id:int):
    res = db.table('students').delete().eq('id',student_id).execute()
    return {"message": "Deleted successfully","data": res.data}


@app.put('/students/Update/{student_id}')
def update_student(student_id: int,student: UpdateStudent):
    try:
         data = student.model_dump()
         res = db.table('students').update(data).eq('id',student_id).execute()

         if res.data:
            return{"message": "Student updated successfully", "data": res.data}
         else:
            return {"message": "Student not found"}

    except Exception as e:
         return {"error": str(e)}        