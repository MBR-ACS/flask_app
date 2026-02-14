import os
from flask import Flask
from dotenv import load_dotenv
from app.database.db import init_db_pool

def create_app():
    # Load environment variables from .env file
    load_dotenv()

    app = Flask(__name__)

    # Set secret key from environment
    app.secret_key = os.getenv('SECRET_KEY')

    # Basic config
    app.config["MYSQL_HOST"] = os.getenv('MYSQL_HOST')
    app.config["MYSQL_USER"] = os.getenv('MYSQL_USER')
    app.config["MYSQL_PASSWORD"] = os.getenv('MYSQL_PASSWORD')
    app.config["MYSQL_DATABASE"] = os.getenv('MYSQL_DATABASE')

    # Initialize DB pool
    with app.app_context():
        init_db_pool()

    # Import and register routes (controllers)
    from app.controllers.student_routes import main_bp
    app.register_blueprint(main_bp)


    return app

