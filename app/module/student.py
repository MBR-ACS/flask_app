from flask import request
from app.database.db import get_db_connection

def list_students():
    conn = get_db_connection()
    students = None
    if conn is None:
        return "Database connection failed", 500
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()
    cursor.close()
    conn.close()
    return students

def add(data):
    """Insert a new student into the database"""
    conn = get_db_connection()
    if conn is None:
        return "Database connection failed", 500

    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO students (name, email) VALUES (%s, %s)",
        (data['name'], data['email'])
    )
    conn.commit()
    cursor.close()
    conn.close()
    return None  # None means success

def update(data):
    """update a existing student into the database"""
    conn = get_db_connection()
    if conn is None:
        return "Database connection failed", 500

    cursor = conn.cursor()
    cursor.execute('UPDATE students SET name=%s, email=%s WHERE id=%s', (data["name"], data['email'], data['id']))
    conn.commit()
    cursor.close()
    conn.close()
    return None  # None means success
