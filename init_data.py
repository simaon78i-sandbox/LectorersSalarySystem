from mysql.connector.abstracts import MySQLCursorAbstract
from typing import Any
from mysql.connector import connect


def get_db_connection_and_cursor():
    connection = connect(
        host = '127.0.0.1',
        port  = '3306',
        user = 'root',
        password = 'root123',
        database = 'keshev_luz'
    )
    cursor = connection.cursor(dictionary=True)
    return connection,cursor

def create_tables():
    connection,cursor = get_db_connection_and_cursor()
    cursor = connection.cursor()
    create_lecturers(cursor)
    create_ecturer_availability(cursor)
    connection.commit()
    cursor.close()
    connection.close()
    
def create_lecturers(cursor:MySQLCursorAbstract):
    sql_quary = """create table if not exists lecturers(
        id int primary key auto_increment,
        name varchar(255) not null,
        hourly_rate	DECIMAL(10,2) not null);"""
    try:
        cursor.execute(sql_quary)
    except Exception as e:
        print(f"Error creating table lecturers:{e}")
    else:
        print('Table lecturers created succesfuly.')

def create_ecturer_availability(cursor:MySQLCursorAbstract):
    sql_quary = """create table if not exists lecturer_availability(
        id int primary key auto_increment,
        lecturer_id int not null,
        day varchar(20) not null,
        start_hour int not null,
        end_hour int not null,
        foreign key(lecturer_id) references lecturers(id))
        ;"""
    try:
        cursor.execute(sql_quary)
    except Exception as e:
        print(f"Error creating table lecturer_availability:{e}")
    else:
        print('Table lecturer_availability created succesfuly')
   
    