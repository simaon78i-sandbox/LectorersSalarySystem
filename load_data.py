import json
from init_data import get_db_connection_and_cursor
import crud_handler

def insert_lecturer(lecturer):
    sql_lecturers_quary = "insert into lecturers(name,hourly_rate) values(%s,%s);"
    sql_lecturer_availability_quary = "insert into lecturer_availability(lecturer_id,day,start_hour,end_hour) values(%s,%s,%s,%s)"
    try:
        connection, cursor = get_db_connection_and_cursor()
        """optional but helping to see where the transaction begin and where it ends"""
        connection.start_transaction()
        cursor.execute(sql_lecturers_quary,(lecturer['name'],lecturer['hourly_rate']))
        id = cursor.lastrowid
        lecturer_id = cursor.lastrowid
        for day,value in lecturer['availability'].items():
            cursor.execute(sql_lecturer_availability_quary,(lecturer_id,day,value['start'],value['end']))
        connection.commit()
        lecturer['id'] = id
        return lecturer
    except Exception as e:
        connection.rollback()
        raise Exception(f'{e}')
    finally:
        cursor.close()
        connection.close()
        
def load_data_from_mock():
    with open("lecturers.json",'r',encoding='utf-8') as js:
        data = json.load(js)
    return data

def insert_from_mock():
    if not get_all():
        return
    data = load_data_from_mock()
    for lecturer in data:
        insert_lecturer(lecturer)
        
def get_all():
    return len(crud_handler.get_all_lecturers())==0