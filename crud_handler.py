from models import Lecturer
from init_data import get_db_connection_and_cursor

def insert_lecturer(lecturer : Lecturer):
    sql_lecturers_quary = "insert into lecturers(name,hourly_rate) values(%s,%s);"
    sql_lecturer_availability_quary = "insert into lecturer_availability(lecturer_id,day,start_hour,end_hour) values(%s,%s,%s,%s)"
    try:
        connection, cursor = get_db_connection_and_cursor()
        """optional but helping to see where the transaction begin and where it ends"""
        connection.start_transaction()
        cursor.execute(sql_lecturers_quary,(lecturer.name,lecturer.hourly_rate))
        lecturer_id = cursor.lastrowid
        for day,value in lecturer.availability.model_dump(exclude_unset=True).items():
            cursor.execute(sql_lecturer_availability_quary,(lecturer_id,day,value['start'],value['end']))
        connection.commit()
        return lecturer.model_dump(exclude_unset=True)
    except Exception as e:
        connection.rollback()
        raise Exception(e)
    finally:
        cursor.close()
        connection.close()
        
        
        
    