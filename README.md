# Flight_tracker

## Описание:
Flight_tracker - CLI-приложение на Python для сбора информации и фильтрации данных о рейсах по странам.

## Стек технологий
* **Язык и управление зависимостями:** python, poetry, python-dotenv
* **Внешние API:** OpenSky API, Nominatim API
* **Интерфейс:** CLI
* **Тестирование и качество кода:** pytest, pytest-cov, isort, black, flake8, mypy 


## Установка
#### Клонируйте репозиторий:
```bash
git clone https://github.com/anton-pugachev-sigma/Flight_tracker
```

#### Установите poetry:
* **Вариант 1 (быстрый):**
```bash
pip install poetry
```
* **Вариант 2 (рекомендуемый):** установите изолированно по [инструкции с официального сайта](https://python-poetry.org).

#### Установите все зависимости:
```bash
poetry install
```

## Запуск приложения
```bash
poetry run python main.py
```

## Тестирование
#### Запуск всех тестов
```bash
poetry run pytest
```

#### Запуск тестов с отчетом о покрытии кода
```bash
poetry run pytest --cov=src --cov-report=html
```

#### Запуск форматеров
```bash
poetry run black .
poetry run isort .
```

#### Запуск линтеров
```bash
poetry run flake8 .
poetry run mypy .
```


## Документация
#### В пакете src содержатся модули:

```airplanes``` - содержит класс для работы с информацией о самолетах.

```api_clients``` - класс для получения информации о самолетах, находящихся в пределах заданной страны с помощью API

```get_root``` - содержит функцию для получения корня проекта

```json_saver``` - содержит класс для работы с информацией о самолетах в json файле

#### Примеры использования api_clients.py
```python
from src.api_clients import APIPlanes

#Получаем координаты России
test_api_plane = APIPlanes()
res = test_api_plane.get_cords("Russia")

#Получаем информацию о самолетах в воздушном пространстве России 
test_api_plane = APIPlanes()
info_planes = test_api_plane.get_info_planes("Russia")
```