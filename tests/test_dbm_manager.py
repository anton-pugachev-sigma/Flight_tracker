import pytest

from src.database import insert_aeroplane_data, insert_country_data
from src.dbm_manager import DBManager


def test_get_countries_and_aeroplanes_count_success(
    create_check_conn, insert_data
) -> None:
    conn = create_check_conn
    dbm_manager = DBManager(conn)
    insert_country_data(conn, "Germany", 41.1851, 82.05862, -180.0, 180.0)
    insert_aeroplane_data(conn, "4b1812", 2, "TVF77HR", 200.0, 4000.0, "Russia")
    insert_aeroplane_data(conn, "4basds", 2, "TVF77HR", 250.0, 4000.0, "Russia")
    insert_aeroplane_data(conn, "4asdasd", 2, "TVF77HR", 300.0, 4000.0, "Russia")
    countries = dbm_manager.get_countries_and_aeroplanes_count()
    assert len(countries) == 2
    assert countries[0]["quantity_plane"] == 3


def test_get_avg_speed_success(create_check_conn, insert_data) -> None:
    conn = create_check_conn
    dbm_manager = DBManager(conn)
    avg_speed = dbm_manager.get_avg_speed()
    assert avg_speed == 250.0


def test_get_aeroplanes_with_higher_speed_success(
    create_check_conn, insert_data
) -> None:
    conn = create_check_conn
    dbm_manager = DBManager(conn)
    aeroplanes = dbm_manager.get_aeroplanes_with_higher_speed()
    assert len(aeroplanes) == 1
    assert aeroplanes[0]["origin_country"] == "Russia"


def test_get_all_aeroplanes_success(create_check_conn, insert_data) -> None:
    conn = create_check_conn
    dbm_manager = DBManager(conn)
    aeroplanes = dbm_manager.get_all_aeroplanes()
    assert len(aeroplanes) == 3
    assert aeroplanes[1]["icao"] == "4basds"


def test_get_aeroplanes_with_keyword_success(create_check_conn, insert_data) -> None:
    conn = create_check_conn
    dbm_manager = DBManager(conn)
    aeroplanes = dbm_manager.get_aeroplanes_with_keyword("as")
    assert len(aeroplanes) == 0
