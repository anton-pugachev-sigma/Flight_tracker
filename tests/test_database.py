from unittest.mock import MagicMock, patch

import psycopg2
import pytest
from psycopg2.extensions import connection as db_connection

from src.database import create_connection_db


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
