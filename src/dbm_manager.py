import psycopg2
from psycopg2.extensions import connection as db_connection
class DBManager:
    """Класс для работы с БД"""

    def __init__(self, conn: db_connection) -> None:
        self.conn = conn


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
            raise psycopg2.ProgrammingError("Произошла ошибка при программировании бд!") from err

        except psycopg2.DatabaseError as err:
            conn.rollback()
            raise psycopg2.DatabaseError("Произошла ошибка, связанная с бд!") from err

