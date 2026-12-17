from fastapi import FastAPI,Path,HTTPException,status
from init_data import create_tables
from models import Lecturer
import crud_handler
import salary_logic
import load_data

create_tables()
load_data.insert_from_mock()

app = FastAPI(title="Lectorers hours managing system")

@app.post('/lecturers',status_code=status.HTTP_201_CREATED)
def insert_lecturer(lecturer:Lecturer):
    try:
        ia_validate_time= crud_handler.validate_time(lecturer)
        res=crud_handler.insert_lecturer(lecturer)
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,detail=f"Internal server error:{e}")
    if not ia_validate_time:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail='start time cannot be after end time.')
    if not res:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail='you must have availability hours correctly.')

@app.get('/lecturers',status_code=status.HTTP_200_OK)
def get_all_lecturers():
    try:
        return crud_handler.get_all_lecturers()
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,detail=f"Internal server error:{e}")

@app.put('/lecturers/{id}',status_code=status.HTTP_200_OK)
def update_lecturer(updated_lecturer:Lecturer,id : int = Path(gt=0)):
    res = None
    try:
        is_valid_time = crud_handler.validate_time(updated_lecturer)
        if is_valid_time:
            res = crud_handler.update_lecturer(id,updated_lecturer)
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,detail=f"Internal server error:{e}")
    if not is_valid_time:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail=f"start cannot be after end")
    if res==-1:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"lecturer not found")
    if not res:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail=f"Bad request.")
    
@app.delete('/lecturers/{id}')
def delete_lecturer(id:int=Path(gt=0)):
    try:
        res = crud_handler.delete_lecturer(id)
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,detail=f"Internal server error:{e}")
    if res==-1:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"lecturer not found")
    
@app.get('/salary/calculate')
def calculate_lecturers_salary():
    try:
        lecturers = crud_handler.get_all_lecturers()
        return salary_logic.get_lecturers_stats(lecturers)
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,detail=f"Internal server error:{e}")
