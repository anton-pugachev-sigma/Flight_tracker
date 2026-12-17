from unittest.mock import MagicMock, patch

import psycopg2
import pytest
from psycopg2.extensions import connection as db_connection

from src.database import (create_connection_db, insert_aeroplane_data,
                          insert_country_data)


@patch("psycopg2.connect")
def test_database_connection_success(mock_value) -> None:
    mock_conn = MagicMock(spec=db_connection)
    mock_value.return_value = mock_conn
    conn = create_connection_db()
    assert conn == mock_conn
    mock_value.assert_called_once()


@patch("psycopg2.connect")
def test_database_connection_raises_error(mock_value) -> None:
    mock_value.side_effect = psycopg2.OperationalError
    with pytest.raises(psycopg2.OperationalError):
        _ = create_connection_db()


def test_database_insert_country_success() -> None:
    mock_conn = MagicMock(spec=db_connection)
    mock_cursor = mock_conn.cursor.return_value.__enter__.return_value
    mock_cursor.fetchone.return_value = (1,)
    country_id = insert_country_data(
        mock_conn, "Russia", 41.1851, 82.05862, -180.0, 180.0
    )
    assert country_id == 1
    mock_cursor.execute.assert_called_once()


def test_database_insert_country_raises_error() -> None:
    mock_conn = MagicMock(spec=db_connection)
    mock_cursor = mock_conn.cursor.return_value.__enter__.return_value
    mock_cursor.execute.side_effect = psycopg2.DataError
    with pytest.raises(psycopg2.DataError):
        insert_country_data(
            mock_conn, 1000, 41.1851, 82.05862, -180.0, 180.0  # type: ignore
        )  # type: ignore


def test_database_insert_aeroplane_success() -> None:
    mock_conn = MagicMock(spec=db_connection)
    mock_cur = mock_conn.cursor.return_value.__enter__.return_value
    mock_cur.fetchone.return_value = (1,)
    aeroplane_id = insert_aeroplane_data(
        mock_conn, "4b1812", 2, "TVF77HR", 200.0, 4000.0, "Russia"
    )
    assert aeroplane_id == 1


def test_database_insert_aeroplane_raises_error() -> None:
    mock_conn = MagicMock(spec=db_connection)
    mock_cur = mock_conn.cursor.return_value.__enter__.return_value
    mock_cur.execute.side_effect = psycopg2.DataError
    with pytest.raises(psycopg2.DataError):
        insert_aeroplane_data(mock_conn, "4b1812", 2, 12, 200.0, 4000.0, 67)  # type: ignore

    mock_cur.execute.assert_called_once()
