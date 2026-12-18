# Flight_tracker

## Описание:
Flight_tracker - CLI-приложение на Python для сбора информации и фильтрации данных о рейсах по странам.

## Стек технологий
* **Язык и управление зависимостями:** python, poetry, python-dotenv
* **Внешние API:** OpenSky API, Nominatim API
* **База данных:** PostgreSQL, psycopg2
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

## Настройка окружения и базы данных
#### Создание файла .env из .env.example

Создайте файл `.env` в корне проекта (по образцу `.env.example`) и укажите ваши параметры подключения к PostgreSQL:

 ```env
DB_NAME=your_db_name
DB_USER=your_user
DB_PASSWORD=your_db_password
DB_HOST=your_host
DB_PORT=your_port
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
  Актуальные результаты покрытия кода доступны в файле: [Отчёт о покрытии тестами](coverage.txt)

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

| Модуль                 | Назначение                                                                                                          |
|:-----------------------|:--------------------------------------------------------------------------------------------------------------------|
| **`aeroplanes.py`**    | ООП-модели самолётов, валидация данных, сравнение по скорости и высоте, преобразование в объекты класса и в словарь |
| **`api_clients.py`**   | ООП-модели API клиентов, получение координат страны, информации о самолётах                                         |
| **`database.py`**      | Управление БД: создание соединения, таблиц, вставка данных и очистка.                                               |                                              
| **`dbm_manager.py`**   | ООП для аналитики данных БД: получение информации о странах и самолётах                                             |
| **`get_root`**         | Получение корня проекта                                                                                             |
| **`json_saver`**       | ООП для работы с json, считывание данных, фильтрация данных, удаление и вставка                                     |
| **`user_interaction`** | Взаимодействие с пользователем в двух режимах: одна страна, множество.                                              |

#### Примеры использования api_clients.py (работы с api клиентами)
```python
from src.api_clients import APIPlanes

#Получаем координаты России
test_api_plane = APIPlanes()
res = test_api_plane.get_cords("Russia")

#Получаем информацию о самолетах в воздушном пространстве России 
test_api_plane = APIPlanes()
info_planes = test_api_plane.get_info_planes("Russia")
```

#### Примеры использования aeroplanes.py (работы с самолётами)

```python
from src.aeroplanes import Aeroplane

# Инициализируем корректные экземпляры aeroplane
aeroplane_1 = Aeroplane("SWR438A", "USA", 4000.0, 200.0)
aeroplane_2 = Aeroplane("SWR438A", "USA", 4000.0, 200.0)
aeroplane_3 = Aeroplane("SWR438A", "USA", 4200.0, 210.0)

# Пример работы валидации данных
try:
    bad_aeroplane = Aeroplane("SWR438A", "USA", 4000, "очень быстро")  # type:ignore
except TypeError as err:
    print(f'Произошла {err}')  # Получаем ошибку, так как скорость должна быть вещественным числом

# Пример работы методов сравнения по скорости
is_best_speed = aeroplane_1.best_speed(aeroplane_3)  # Вернёт False, так как скорость 1-го самолёта ниже 3-го
is_equal_speed = aeroplane_1.equal_speed(aeroplane_2)  # Вернёт True, т.к скорости 1-го и 2-го самолёта равны

# Пример работы методов сравнения по высоте
is_best_high = aeroplane_1.best_high_m(aeroplane_3)  # Вернёт False, так как высота 1-го самолёта ниже 3-го
is_equal_high = aeroplane_1.equal_high_m(aeroplane_2)  # Вернёт True, так как высоты 1-го и 2-го самолёта равны

# Пример работы метода преобразования из словаря в список объектов класса
dictionary = {

    "states": [
        [
            "511187",
            "MBU9AG  ",
            "Estonia",
            1795594958,
            1795594959,
            6.6741,
            46.9037,
            11277.6,
            False,
            218.48,
            230.35,
            0.33,
            None,
            11193.78,
            "6665",
            False,
            0,
        ]
    ]
}
aeroplanes = Aeroplane.cast_to_object_list(dictionary)  # вернёт список экземпляров класса
aeroplane_check = aeroplanes[0].country  # Вернёт 'Estonia'

# Пример работы метода преобразования атрибутов экземпляра в словарь
aeroplane_to_dict = Aeroplane("SWR438A", "USA", 4000.0, 200.0)
dict_data = aeroplane_to_dict.become_to_dict()  # вернёт словарь, где ключи - названия атрибутов класса.
```

#### Примеры использования database.py (Базы данных)

```python
from src.database import (create_connection_db, create_countries_table, create_aeroplanes_table, insert_country_data,
                          insert_aeroplane_data, clear_tables)
# Инициализируем БД
connection = create_connection_db() # Создаём соединение с БД
create_countries_table(connection) # Создаём таблицу стран
create_aeroplanes_table(connection) # Создаём таблицу самолётов

# Вставляем данные о странах
insert_country_data(connection, 'Russia', 41.1851, -180.0, 82.05862, 180.0) 
insert_country_data(connection, 'Germany', 41.1851, -180.0, 82.05862, 180.0)

# Вставляем данные о самолётах
insert_aeroplane_data(connection, '4b1812', 1, 'TVF77HR', 200.0, 4000.0, 'Russia')
insert_aeroplane_data(connection, '4basds', 2, 'TVF77pp', 250.0, 4000.0, 'Russia')
insert_aeroplane_data(connection, '4asdasd', 1, 'TVF77pp', 300.0, 4000.0, 'Russia')

# Заканчиваем работу с БД
clear_tables(connection) # Удаляем все данные из таблиц
connection.close() # Закрываем соединение с БД
```

#### Примеры использования dbm_manager.py (аналитики данных БД)

```python
from src.database import create_connection_db
from src.dbm_manager import DBManager
connection = create_connection_db() # Подключаемся к БД
dbm_manager = DBManager(connection) # Инициализируем класс аналитики данных БД

# Проводим аналитику данных стран и самолётов

# Получаем количество самолётов по странам
countries = dbm_manager.get_countries_and_aeroplanes_count()
# Пример вывода: [RealDictRow({"country_name": 'Germany', "quantity_plane": 142}), ...]

# Получаем информацию о всех самолетах
aeroplanes = dbm_manager.get_all_aeroplanes()
# Пример вывода: [RealDictRow({'aeroplane_id': 1, 'icao': '46b82b', 'country_name': 'Spain', 'callsign': 'AEE710', 'speed': 250.51, 'altitude': 998.22, 'origin_country': 'Greece'}), ...]

# Рассчитываем среднюю скорость
avg_speed = dbm_manager.get_avg_speed()
# Вывод: 214.4545

# Получаем информацию о самолетах, скорость которых выше средней
fast_aeroplanes = dbm_manager.get_aeroplanes_with_higher_speed()
# Пример вывода: [RealDictRow({'aeroplane_id': 1, 'icao': '46b82b', 'country_name': 'Spain', 'callsign': 'AEE710', 'speed': 250.51, 'altitude': 998.22, 'origin_country': 'Greece'}), ...]

# Получаем информацию о самолетах, отфильтрованных по позывному
filtered_aeroplanes = dbm_manager.get_aeroplanes_with_keyword('EE')
# Пример вывода: [RealDictRow({'aeroplane_id': 1, 'icao': '46b82b', 'country_name': 'Spain', 'callsign': 'AEE710', 'speed': 250.51, 'altitude': 998.22, 'origin_country': 'Greece'}), ...]
connection.close()
```


## Глоссарий
- **БД** - база данных
