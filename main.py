from fastapi import FastAPI,Path,Query,HTTPException,status
from init_data import create_tables
from models import Lecturer
import crud_handler

create_tables()

app = FastAPI(title="Lectorers hours managing system")

@app.post('/lecturers',status_code=status.HTTP_201_CREATED)
def insert_lecturer(lecturer:Lecturer):
    try:
        return crud_handler.insert_lecturer(lecturer)
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,detail=f"Internal server error:{e}")
    
        