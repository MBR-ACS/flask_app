from flask import Blueprint, render_template, request, redirect, url_for, flash
import mysql.connector
from mysql.connector import Error
from flask import current_app as app

from app.db import get_db_connection

main_bp = Blueprint('main', __name__)

'''def get_db_connection():
    config = {
        'host': app.config['MYSQL_HOST'],
        'user': app.config['MYSQL_USER'],
        'password': app.config['MYSQL_PASSWORD'],
        'database': app.config['MYSQL_DATABASE']
    }
    try:
        conn = mysql.connector.connect(**config)
        return conn
    except Error as e:
        print(f"Error connecting to MySQL: {e}")
        return None'''

@main_bp.route('/')
def index():
    conn = get_db_connection()
    if conn is None:
        return "Database connection failed", 500
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()
    cursor.close()
    conn.close()
    return render_template('index.html', students=students)

@main_bp.route('/add', methods=['GET', 'POST'])
def add_student():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']

        conn = get_db_connection()
        if conn is None:
            return "Database connection failed", 500
        cursor = conn.cursor()
        cursor.execute("INSERT INTO students (name, email) VALUES (%s, %s)", (name, email))
        conn.commit()
        cursor.close()
        conn.close()
        flash('Student added successfully!', 'success')
        return redirect(url_for('main.index'))
    return render_template('add_student.html')

# Edit Student
@main_bp.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_student(id):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        cursor.execute('UPDATE students SET name=%s, email=%s WHERE id=%s', (name, email, id))
        conn.commit()
        conn.close()
        flash('Student updated successfully!')
        return redirect(url_for('main.index'))

    cursor.execute('SELECT * FROM students WHERE id=%s', (id,))
    student = cursor.fetchone()
    conn.close()
    return render_template('edit.html', student=student)

# Delete Student
@main_bp.route('/delete/<int:id>')
def delete_student(id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('DELETE FROM students WHERE id=%s', (id,))
    conn.commit()
    conn.close()
    flash('Student deleted successfully!')
    return redirect(url_for('main.index'))
