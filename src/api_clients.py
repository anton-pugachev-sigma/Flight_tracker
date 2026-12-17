import time
from abc import ABC, abstractmethod

import requests


class APIClient(ABC):
    """Класс шаблон для работы с API сервисами"""

    @abstractmethod
    def get_cords(self, country: str):
        pass

    @abstractmethod
    def get_info_planes(self, country: str, cords: list | None = None):
        pass


class APIPlanes(APIClient):
    """Класс для получения информации о самолетах, находящихся в пределах заданной страны"""

    # country: str
    def __init__(self) -> None:
        self.url_nominatim = "https://nominatim.openstreetmap.org/search"
        self.url_opensky = "https://opensky-network.org/api/states/all"

    def get_cords(self, country: str) -> list[float]:
        """Получение координат для заданной страны"""
        params = {"country": country, "format": "json"}
        headers = {
            "User-Agent": "FlightTrackerProject/1.0 (cheboksary_dev_2026@gmail.com)"
        }
        try:
            response = requests.get(
                url=self.url_nominatim, params=params, headers=headers
            )
            res = response.json()

            if not res:
                cords = []
            else:
                cords = list(map(float, res[0]["boundingbox"]))
            return cords
        except (requests.exceptions.RequestException, ValueError):
            return []

    def get_info_planes(self, country: str, cords: list | None = None):
        """Получение информации о самолёте"""
        url = self.url_opensky
        if cords is None:
            cords = self.get_cords(country)

        if not cords:
            return {}
        params = {
            "lamin": cords[0],
            "lomin": cords[2],
            "lamax": cords[1],
            "lomax": cords[3],
        }

        headers = {"User-Agent": "super_user"}
        try:
            response = requests.get(url=url, params=params, headers=headers)
            res = response.json()
            time.sleep(1.5)
            return res
        except (requests.exceptions.RequestException, ValueError):
            return {}
