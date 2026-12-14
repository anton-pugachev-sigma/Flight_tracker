import os

import psycopg2
from dotenv import load_dotenv
from psycopg2.extensions import connection as db_connection

load_dotenv()


def create_connection_db() -> db_connection:
    try:
        db_name = os.getenv("DB_NAME")
        db_user = os.getenv("DB_USER")
        password = os.getenv("DB_PASSWORD")
        db_host = os.getenv("DB_HOST")
        db_port = os.getenv("DB_PORT")
        connection = psycopg2.connect(
            dbname=db_name,
            dbuser=db_user,
            password=password,
            dbhost=db_host,
            dbport=db_port,
        )
        return connection
    except psycopg2.OperationalError as err:
        raise psycopg2.OperationalError("Ошибка подключения к бд!") from err
