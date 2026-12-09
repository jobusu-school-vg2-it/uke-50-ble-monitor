import os
from contextlib import contextmanager
from pathlib import Path
 
import mysql.connector
from dotenv import load_dotenv
from mysql.connector import Error
from mysql.connector.cursor import MySQLCursorDict
 
# Load .env from the same folder as this file, so it works no matter
# which directory the calling script is run from.
load_dotenv(Path(__file__).resolve().parent / ".env")
 
 
def _config():
    """Read connection settings from the environment."""
    
    config = {
        "host": os.getenv("DB_HOST", "localhost"),
        "port": int(os.getenv("DB_PORT", "3306")),
        "user": os.getenv("DB_USER"),
        "password": os.getenv("DB_PASSWORD"),
        "database": os.getenv("DB_NAME"),
    }
    
    missing = [
        name
        for name, key in (("DB_USER", "user"), ("DB_PASSWORD", "password"), ("DB_NAME", "database"))
        if not config[key]
    ]
    
    if missing:
        raise RuntimeError(f"Missing values in .env: {', '.join(missing)}")
    
    return config
 
 
@contextmanager
def _connection():
    """Open a connection and always close it afterwards."""
    conn = mysql.connector.connect(**_config())
    try:
        yield conn
    finally:
        conn.close()
 
 
def execute(sql: str, params: list):
    """
    Run a single SQL statement.
 
    Returns:
        - list of dicts   for statements that return rows (SELECT, SHOW, ...)
        - lastrowid       for INSERT statements
        - rowcount        for everything else (UPDATE, DELETE, ...)
    """
    with _connection() as conn:
        cursor: MySQLCursorDict = conn.cursor(dictionary=True) # type: ignore[assignment]
        try:
            cursor.execute(sql, params)
 
            if cursor.with_rows:
                return cursor.fetchall()
 
            conn.commit()
            if sql.lstrip().upper().startswith("INSERT"):
                return cursor.lastrowid
            
            return cursor.rowcount
        
        except Error:
            conn.rollback()
            raise
        
        finally:
            cursor.close()
 
 
def executemany(sql: str, rows) -> int:
    """
    Run the same statement for many rows of parameters. All rows are committed together; if one
    fails, none are saved.
 
    Returns the number of affected rows.
    """
    with _connection() as conn:
        cursor = conn.cursor()
        try:
            cursor.executemany(sql, rows)
            conn.commit()
            return cursor.rowcount
        except Error:
            conn.rollback()
            raise
        finally:
            cursor.close()