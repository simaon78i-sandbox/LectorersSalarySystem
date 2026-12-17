import json
import crud_handler

def load_data_from_mock():
    with open("lecturers.json",'r',encoding='utf-8') as js:
        data = json.load(js)
    return data

def insert_from_mock():
    data = load_data_from_mock()
    for lecturer in data:
        crud_handler.insert_lecturer(lecturer)