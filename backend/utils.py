import cx_Oracle
from config import DATABASE_CONFIG

def get_db_connection():
    return cx_Oracle.connect(
        DATABASE_CONFIG["user"],
        DATABASE_CONFIG["password"],
        DATABASE_CONFIG["dsn"]
    )

def dict_from_cursor(cursor):
    columns = [col[0].lower() for col in cursor.description]
    return [dict(zip(columns, row)) for row in cursor.fetchall()]
