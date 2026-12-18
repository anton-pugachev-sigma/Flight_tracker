import psycopg2
from psycopg2.extensions import connection as db_connection
from psycopg2.extras import RealDictCursor, RealDictRow


class DBManager:
    """Класс для аналитики данных БД"""

    def __init__(self, conn: db_connection) -> None:
        self.conn = conn

    def get_countries_and_aeroplanes_count(self) -> list[RealDictRow]:
        """Метод для получения списка стран и кол-ва самолётов в их воздушном пространстве"""
        conn = self.conn
        try:
            with conn.cursor(cursor_factory=RealDictCursor) as cur:
                get_countries = """
                SELECT country_name, COUNT(aeroplane_id) as quantity_plane
                FROM countries
                LEFT JOIN aeroplanes USING(country_id)
                GROUP BY country_id
                ORDER BY quantity_plane;
                """
                cur.execute(get_countries)
                planes = cur.fetchall()
            return planes
        except psycopg2.DatabaseError as err:
            conn.rollback()
            raise psycopg2.DatabaseError("Произошла ошибка, связанная с бд!") from err

    def get_all_aeroplanes(self) -> list[RealDictRow]:
        """Метод для получения информации о всех самолётах"""
        conn = self.conn
        try:
            with conn.cursor(cursor_factory=RealDictCursor) as cur:
                get_aeroplanes = """
                SELECT aeroplane_id, icao, country_name, callsign, speed, altitude, origin_country
                FROM aeroplanes
                JOIN countries USING(country_id);
                """
                cur.execute(get_aeroplanes)
                planes = cur.fetchall()
            return planes
        except psycopg2.DatabaseError as err:
            conn.rollback()
            raise psycopg2.DatabaseError("Произошла ошибка, связанная с бд!") from err

    def get_avg_speed(self) -> float:
        """Метод для расчёта средней скорости самолётов"""
        conn = self.conn
        try:
            with conn.cursor() as cur:
                calculate_avg_speed = """
                SELECT AVG(speed)
                FROM aeroplanes;
                """
                cur.execute(calculate_avg_speed)
                row = cur.fetchone()
                if row is None or (row[0] is None):
                    avg_speed = 0.0
                else:
                    avg_speed = round(row[0], 4)
            return avg_speed

        except psycopg2.ProgrammingError as err:
            conn.rollback()
            raise psycopg2.ProgrammingError(
                "Произошла ошибка при программировании бд!"
            ) from err

        except psycopg2.DatabaseError as err:
            conn.rollback()
            raise psycopg2.DatabaseError("Произошла ошибка, связанная с бд!") from err

    def get_aeroplanes_with_higher_speed(self) -> list[RealDictRow]:
        """Метод для получения списка самолётов, скорость которых выше средней"""
        conn = self.conn
        try:
            with conn.cursor(cursor_factory=RealDictCursor) as cur:
                get_aeroplanes = """
                SELECT aeroplane_id, icao, country_name, callsign, speed, altitude, origin_country
                FROM aeroplanes
                JOIN countries USING(country_id)
                WHERE speed > (SELECT AVG(speed) FROM aeroplanes)
                ORDER BY speed DESC;
                """
                cur.execute(get_aeroplanes)
                planes = cur.fetchall()
            return planes
        except psycopg2.DatabaseError as err:
            conn.rollback()
            raise psycopg2.DatabaseError("Произошла ошибка, связанная с бд!") from err

    def get_aeroplanes_with_keyword(self, temp: str) -> list[RealDictRow]:
        """Метод для получения самолётов, в позывном которого содержатся переданные символы"""
        conn = self.conn
        try:
            with conn.cursor(cursor_factory=RealDictCursor) as cur:
                get_aeroplanes = """
                SELECT aeroplane_id, icao, country_name, callsign, speed, altitude, origin_country
                FROM aeroplanes
                JOIN countries USING(country_id)
                WHERE callsign ILIKE %(keyword)s;
                """
                cur.execute(get_aeroplanes, {"keyword": f"%{temp}%"})
                planes = cur.fetchall()
            return planes
        except psycopg2.DatabaseError as err:
            conn.rollback()
            raise psycopg2.DatabaseError("Произошла ошибка, связанная с бд!") from err
