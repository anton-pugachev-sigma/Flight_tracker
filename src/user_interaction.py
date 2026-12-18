import time
from typing import Any

import psycopg2
from psycopg2.extensions import connection as db_connection

from src.aeroplanes import Aeroplane
from src.api_clients import APIPlanes
from src.database import (
    create_connection_db,
    insert_aeroplane_data,
    insert_country_data,
)
from src.dbm_manager import DBManager
from src.json_saver import JsonFileSaver


def ask_yes_no() -> bool:
    """Функция для получения согласия или отказа пользователя"""
    while True:
        flag = input().lower()
        if flag == "yes":
            return True
        elif flag == "no":
            return False
        else:
            print("Введите Yes/No")


def single_country_mode():
    """Функция для работы с режимом одной страны"""
    country = input("Введите название страны: ")
    while True:
        try:
            top_n = int(input("Введите количество самолетов для вывода в топ N: "))
            if isinstance(top_n, int) and top_n > 0:
                break
            elif top_n == 0:
                print("Введите положительное число")
            raise ValueError
        except ValueError:
            print("Введите число")

    filter_words = input(
        "Введите названия стран для фильтрации по стране регистрации: "
    ).split()
    api = APIPlanes()
    aeroplanes = api.get_info_planes(country)
    aeroplanes = Aeroplane.cast_to_object_list(aeroplanes)

    json_saver = JsonFileSaver()
    for plane in aeroplanes:
        json_saver.insert_info_plane(plane)

    top_planes = sorted(aeroplanes, reverse=True)[:top_n]
    filtered_planes = []
    for reg_country in filter_words:
        filtered_plane = json_saver.get_filtered_data(country=reg_country)
        filtered_planes.extend(filtered_plane)

    print(f"{top_n} самолетов:")
    for top_plane in top_planes:
        print(top_plane)
    print("Отфильтрованные самолеты по странам:")
    for country_plane in filtered_planes:
        print(country_plane)


def clear_tables(conn: db_connection):
    """Функция для очистки таблицы"""
    try:
        with conn.cursor() as cur:
            truncate_table_country = """
                TRUNCATE TABLE countries RESTART IDENTITY CASCADE;
                """
            cur.execute(truncate_table_country)
        conn.commit()
    except psycopg2.DatabaseError as err:
        raise psycopg2.DatabaseError("Произошла ошибка при работе с БД!") from err


def ask_quantity_countries() -> list:
    """Функция для получения количества стран для отслеживания"""
    print("Введите кол-во стран для отслеживания")
    cnt = int(input())
    countries = []
    while cnt > 0:
        print("Введите название страны для поиска информации")
        countries.append(input())
        cnt -= 1
        print(f"Осталось ввести {cnt} стран")
    return countries


def process_countries_and_planes(conn: db_connection, countries: list):
    """Функция для обработки данных стран и самолётов"""
    api = APIPlanes()
    for country in countries:
        # print(country)
        cords = api.get_cords(country)
        if len(cords) < 4:
            print(f"Программа не смогла обработать  страну: {country}")
            continue
        lamin = cords[0]
        lomin = cords[2]
        lamax = cords[1]
        lomax = cords[3]
        country_id = insert_country_data(conn, country, lamin, lomin, lamax, lomax)
        aeroplane_data = api.get_info_planes(country, cords)
        for aeroplane in aeroplane_data.get("states") or []:
            icao = aeroplane[0]
            callsign = aeroplane[1]
            if callsign is not None:
                callsign = callsign.strip()

            origin_country = aeroplane[2]
            speed = aeroplane[9]
            if speed is not None:
                speed = float(aeroplane[9])
            altitude = aeroplane[7]
            if altitude is not None:
                altitude = float(aeroplane[7])
            insert_aeroplane_data(
                conn, icao, country_id, callsign, speed, altitude, origin_country
            )
        time.sleep(1)


def print_aeroplane(plane: dict[str, Any]) -> str:
    """Метод для вывода читаемой информации о самолёте"""
    beautiful_string = f"""
    ID: {plane['aeroplane_id']} | ICAO: {plane['icao']} | Country_name: {plane['country_name']} | Callsign: {plane['callsign']} |
    Speed: {plane['speed']} | Altitude: {plane['altitude']} | Origin_country: {plane['origin_country']}
    """
    return beautiful_string


def display_countries_quantity_planes_info(dbm_manager: DBManager):
    """Функция для отображения информации о странах и кол-ве самолётов в их воздушном пространстве"""
    print("Получить список всех стран и кол-ва самолётов в них? Yes/No?")
    flag = ask_yes_no()
    if flag:
        countries_and_planes = dbm_manager.get_countries_and_aeroplanes_count()
        print("=== Количество самолётов по странам === ")
        for country in countries_and_planes[:10]:
            country_name = country["country_name"]
            quantity_plane = country["quantity_plane"]
            print(f"{country_name}: {quantity_plane}")


def display_aeroplanes(dbm_manager: DBManager):
    """Функция для отображения информации о самолётах"""
    print("Получить информацию о всех самолётах? Yes/No?")
    flag = ask_yes_no()
    if flag:
        planes = dbm_manager.get_all_aeroplanes()
        print("=== Данные о самолётах ===")
        for plane in planes[:10]:
            string_plane = print_aeroplane(plane)
            print(string_plane)


def display_avg_speed(dbm_manager: DBManager):
    """Функция для отображения средней скорости самолёта"""
    print("Рассчитать среднюю скорость самолётов? Yes/No?")

    flag = ask_yes_no()
    if flag:
        avg_speed = dbm_manager.get_avg_speed()
        print(f"Средняя скорость самолётов: {avg_speed}")


def display_aeroplanes_more_avg_speed(dbm_manager: DBManager):
    """Функция для отображения информации о самолётах, скорость которых выше средней"""
    print("Вывести информацию о самолётах, скорость которых выше средней? Yes/No?")
    flag = ask_yes_no()
    if flag:
        speed_planes = dbm_manager.get_aeroplanes_with_higher_speed()
        print("=== Данные о самолётах, скорость которых выше средней ===")
        for plane in speed_planes[:10]:
            string_plane = print_aeroplane(plane)
            print(string_plane)


def display_filtered_aeroplanes(dbm_manager: DBManager):
    """Функция для отображения самолётов, позывной которых соответствует шаблону"""
    print(
        "Вывести информацию о самолётах, в позывном которых будут заданные символы? Yes/No?"
    )
    flag = ask_yes_no()
    if flag:
        print("Введите символы для фильтрации")
        temp = input()
        filtered_planes = dbm_manager.get_aeroplanes_with_keyword(temp)
        print("=== Данные об отфильтрованных самолётах ===")
        for plane in filtered_planes[:10]:
            string_plane = print_aeroplane(plane)
            print(string_plane)


def multiple_country_mode():
    """Функция для работы с режимом множества стран"""
    conn = create_connection_db()
    try:
        clear_tables(conn)
        countries = ask_quantity_countries()
        process_countries_and_planes(conn, countries)
        dbm_manager = DBManager(conn)
        display_countries_quantity_planes_info(dbm_manager)
        display_aeroplanes(dbm_manager)
        display_avg_speed(dbm_manager)
        display_aeroplanes_more_avg_speed(dbm_manager)
        display_filtered_aeroplanes(dbm_manager)

    except psycopg2.DatabaseError as err:
        raise psycopg2.DatabaseError("Произошла ошибка при работе с БД!") from err

    finally:
        conn.close()
