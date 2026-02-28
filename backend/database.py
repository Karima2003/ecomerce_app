import cx_Oracle
from config import ORACLE_USER, ORACLE_PASSWORD, ORACLE_DSN

def get_connection():
    return cx_Oracle.connect(ORACLE_USER, ORACLE_PASSWORD, ORACLE_DSN)
