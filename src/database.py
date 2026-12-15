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
            user=db_user,
            password=password,
            host=db_host,
            port=db_port,
        )
        return connection
    except psycopg2.OperationalError as err:
        raise psycopg2.OperationalError("Ошибка подключения к бд!") from err


def insert_country_data(
    connection: db_connection,
    country_name: str,
    lamin: float,
    lomin: float,
    lamax: float,
    lomax: float,
) -> int:

    country_data = {
        "country_name": country_name,
        "lamin": lamin,
        "lomin": lomin,
        "lamax": lamax,
        "lomax": lomax,
    }

    try:
        with connection.cursor() as cur:
            query = """
            INSERT INTO countries (country_name, lamin, lomin,lamax, lomax)
            VALUES(%(country_name)s, %(lamin)s, %(lomin)s, %(lamax)s, %(lomax)s)
            RETURNING country_id;
            """
            cur.execute(query, country_data)
            row = cur.fetchone()
        connection.commit()
        if row is None:
            raise psycopg2.DataError
        country_id = row[0]
        return country_id

    except psycopg2.DataError as err:
        connection.rollback()
        raise psycopg2.DataError("Произошла ошибка обработки данных!") from err

    except psycopg2.IntegrityError as err:
        connection.rollback()
        raise psycopg2.IntegrityError("Нарушена реляционная целостность БД!") from err

    except psycopg2.DatabaseError as err:
        connection.rollback()
        raise psycopg2.DatabaseError("Произошла ошибка, связанная с бд!") from err


# def insert
