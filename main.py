from fastapi import FastAPI,Path,Query,HTTPException
from init_data import create_tables


create_tables()
app = FastAPI(title="Lectorers hours managing system")


