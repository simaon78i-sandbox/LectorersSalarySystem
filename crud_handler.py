from pygments.token import Error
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
        id = cursor.lastrowid
        lecturer_id = cursor.lastrowid
        lecturer_data = lecturer.availability.model_dump(exclude_unset=True)
        if len(lecturer_data)==0:
            return None
        for day,value in lecturer_data.items():
            cursor.execute(sql_lecturer_availability_quary,(lecturer_id,day,value['start'],value['end']))
        connection.commit()
        dict_to_return =lecturer.model_dump(exclude_unset=True)
        dict_to_return['id'] = id
        return dict_to_return
    except Exception as e:
        connection.rollback()
        raise Exception(f'{e}')
    finally:
        cursor.close()
        connection.close()
        
def get_all_lecturers():
    sql_quary = """
    select * 
    from lecturers as l inner join lecturer_availability as la
    on l.id = la.lecturer_id;"""
    try:
        connection,cursor = get_db_connection_and_cursor()
        cursor.execute(sql_quary)
        return cursor.fetchall()
    finally:
        cursor.close()
        connection.close()
        
def update_lecturer(id:int,updated_lecturer:Lecturer):
    is_exists = validate_lecturer_exsits(id)
    if not is_exists:
        return -1
    sql_quary_lecturers = "update lecturers set name=%s,hourly_rate=%s where id=%s;"
    sql_delete = 'delete from lecturer_availability where lecturer_id = %s;'
    sql_quary_lecturer_availability  = "insert into lecturer_availability(lecturer_id,day,start_hour,end_hour) values(%s,%s,%s,%s)"
    try:
        connection,cursor = get_db_connection_and_cursor()
        connection.start_transaction()
        print(sql_quary_lecturers)
        cursor.execute(sql_quary_lecturers,(updated_lecturer.name,updated_lecturer.hourly_rate,id))
        cursor.execute(sql_delete,(id,))
        for day,value in updated_lecturer.availability.model_dump(exclude_unset=True).items():
            cursor.execute(sql_quary_lecturer_availability,(id,day,value['start'],value['end']))
        connection.commit()
        return updated_lecturer.model_dump(exclude_unset=True)
    except Exception as e:
        connection.rollback()
        raise Exception(f'{e}')
    finally:
        cursor.close()
        connection.close()
        
def delete_lecturer(id:int):
    res = validate_lecturer_exsits(id)
    if not res:
        return -1
    sql_lecturers = "delete from lecturers where id=%s;"
    sql_lecturer_availability = "delete from lecturer_availability where lecturer_id = %s;"
    try:
        connection , cursor = get_db_connection_and_cursor()
        connection.start_transaction()
        cursor.execute(sql_lecturer_availability,(id,))
        cursor.execute(sql_lecturers,(id,))
        connection.commit()
        return True
    except Exception as e:
        connection.rollback()
        raise Exception(f'{e}')
    finally:
        cursor.close()
        connection.close()
            
def validate_time(lecturer:Lecturer):
    for day,value in lecturer.availability.model_dump(exclude_unset=True).items():
        if value['start'] > value['end']:
            return None
    return True

def validate_lecturer_exsits(id:int):
    sql_quary = 'select * from lecturers where id = %s;'
    try:
        connection,cursor = get_db_connection_and_cursor()
        cursor.execute(sql_quary,(id,))
        return len(cursor.fetchall()) >0
    finally:
        cursor.close()
        connection.close()

def get_all_lecturers_available():
    sql_quary = 'select * from lecturer_availability;'
    try:
        connection,cursor = get_db_connection_and_cursor()
        cursor.execute(sql_quary)
        return cursor.fetchall()
    finally:
        cursor.close()
        connection.close()