import os

import psycopg2
from dotenv import load_dotenv
from psycopg2.extensions import connection as db_connection

load_dotenv()


def create_connection_db(db_name: str | None = None) -> db_connection:
    """Функция для создания соединения с БД"""
    try:
        if db_name is None:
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


def create_countries_table(connection: db_connection):
    """Функция для создания таблицы стран"""
    try:
        with connection.cursor() as cur:
            create_table_country = """
            CREATE TABLE IF NOT EXISTS countries
            (
              country_id SERIAL,
              country_name VARCHAR(100) UNIQUE NOT NULL,
              lamin NUMERIC(7, 4) NOT NULL,
              lomin NUMERIC(7, 4) NOT NULL,
              lamax NUMERIC(7, 4) NOT NULL,
              lomax NUMERIC(7, 4) NOT NULL,
              CONSTRAINT pk_country_id PRIMARY KEY (country_id)
            );
            """
            cur.execute(create_table_country)
        connection.commit()
    except psycopg2.DatabaseError as err:
        raise psycopg2.DatabaseError("Произошла ошибка при работе с БД!") from err


def create_aeroplanes_table(connection: db_connection):
    """Функция для создания таблицы самолётов"""
    try:
        with connection.cursor() as cur:
            create_table_aeroplane = """
            CREATE TABLE IF NOT EXISTS aeroplanes
            (
              aeroplane_id SERIAL,
              icao VARCHAR(100) NOT NULL,
              country_id INT NOT NULL,
              callsign VARCHAR(100),
              speed FLOAT,
              altitude FLOAT,
              origin_country VARCHAR(100),
              CONSTRAINT pk_aeroplane_id PRIMARY KEY(aeroplane_id),
              CONSTRAINT fk_country_id  FOREIGN KEY (country_id) REFERENCES countries(country_id)
            );
            """
            cur.execute(create_table_aeroplane)
        connection.commit()
    except psycopg2.DatabaseError as err:
        raise psycopg2.DatabaseError("Произошла ошибка при работе с БД!") from err


def insert_country_data(
    connection: db_connection,
    country_name: str,
    lamin: float,
    lomin: float,
    lamax: float,
    lomax: float,
) -> int:
    """Функция для вставки данных о стране в БД"""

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
            INSERT INTO countries (country_name, lamin, lomin, lamax, lomax)
            VALUES(%(country_name)s, %(lamin)s, %(lomin)s, %(lamax)s, %(lomax)s)
            RETURNING country_id;
            """
            cur.execute(query, country_data)
            row = cur.fetchone()
        if row is None:
            raise psycopg2.DataError
        country_id = row[0]
        connection.commit()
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


def insert_aeroplane_data(
    connection: db_connection,
    icao: str,
    country_id: int,
    callsign: str | None,
    speed: float | None,
    altitude: float | None,
    origin_country: str | None,
) -> int:
    """Функция для вставки данных о самолёте в БД"""
    plane_data = {
        "icao": icao,
        "country_id": country_id,
        "callsign": callsign,
        "speed": speed,
        "altitude": altitude,
        "origin_country": origin_country,
    }
    try:
        with connection.cursor() as cur:
            query = """
            INSERT INTO aeroplanes (icao, country_id, callsign, speed, altitude, origin_country)
            VALUES(%(icao)s, %(country_id)s, %(callsign)s, %(speed)s, %(altitude)s, %(origin_country)s)
            RETURNING aeroplane_id
            """
            cur.execute(query, plane_data)
            row = cur.fetchone()
        if row is None:
            raise psycopg2.DataError
        aeroplane_id = row[0]
        connection.commit()
        return aeroplane_id
    except psycopg2.DataError as err:
        connection.rollback()
        raise psycopg2.DataError("Произошла ошибка обработки данных!") from err

    except psycopg2.IntegrityError as err:
        connection.rollback()
        raise psycopg2.IntegrityError("Нарушена реляционная целостность БД!") from err

    except psycopg2.DatabaseError as err:
        connection.rollback()
        raise psycopg2.DatabaseError("Произошла ошибка, связанная с бд!") from err


def clear_tables(connection: db_connection):
    """Функция для очистки таблиц"""
    try:
        with connection.cursor() as cur:
            truncate_table_country = """
                TRUNCATE TABLE countries RESTART IDENTITY CASCADE;
                """
            cur.execute(truncate_table_country)
        connection.commit()
    except psycopg2.DatabaseError as err:
        raise psycopg2.DatabaseError("Произошла ошибка при работе с БД!") from err
