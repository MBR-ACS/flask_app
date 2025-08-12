import os
from mysql.connector import pooling
from flask import current_app as app

# Create connection pool at app startup
pool = None

def init_db_pool():
    global pool
    pool = pooling.MySQLConnectionPool(
        pool_name="flask_pool",
        pool_size=5,
        pool_reset_session=True,
        host=app.config['MYSQL_HOST'],
        user=app.config['MYSQL_USER'],
        password=app.config['MYSQL_PASSWORD'],
        database=app.config['MYSQL_DATABASE']
    )

def get_db_connection():
    if pool is None:
        init_db_pool()
    return pool.get_connection()
