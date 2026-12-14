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

| Модуль               | Назначение                                                                                                          |
|:---------------------|:--------------------------------------------------------------------------------------------------------------------|
| **`airplanes.py`**   | ООП-модели самолётов, валидация данных, сравнение по скорости и высоте, преобразование в объекты класса и в словарь |
| **`api_clients.py`** | ООП-модели API клиентов, получение координат страны, информации о самолётах                                         |
| **`get_root`**       | Получение корня проекта                                                                                             |
| **`json_saver`**     | ООП для работы с json, считывание данных, фильтрация данных, удаление и вставка                                     |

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

#### Примеры использования airplanes.py (работа с самолётами)
```python
from src.airplanes import Airplane
# Инициализируем корректные экземпляры Airplane
airplane_1 = Airplane("SWR438A", "USA", 4000.0, 200.0) 
airplane_2 = Airplane("SWR438A", "USA", 4000.0, 200.0)
airplane_3 = Airplane("SWR438A", "USA", 4200.0, 210.0)

#Пример работы валидации данных
try:
    bad_airplane = Airplane("SWR438A", "USA", 4000, "очень быстро") # type:ignore
except TypeError as err:
    print(f'Произошла {err}') # Получаем ошибку, так как скорость должна быть вещественным числом

    
#Пример работы методов сравнения по скорости
is_best_speed = airplane_1.best_speed(airplane_3) # Вернёт False, так как скорость 1-го самолёта ниже 3-го
is_equal_speed = airplane_1.equal_speed(airplane_2) # Вернёт True, т.к скорости 1-го и 2-го самолёта равны

#Пример работы методов сравнения по высоте
is_best_high = airplane_1.best_speed(airplane_3) # Вернёт False, так как высота 1-го самолёта ниже 3-го
is_equal_high = airplane_1.equal_speed(airplane_2) # Вернёт True, так как высоты 1-го и 2-го самолёта равны


#Пример работы метода преобразования из словаря в список объектов класса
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
airplanes = Airplane.cast_to_object_list(dictionary) # вернёт список экземпляров класса
airplane_check = airplanes[0].country # Вернёт 'Estonia'

#Пример работы метода преобразования атрибутов экземпляра в словарь
airplane_to_dict = Airplane("SWR438A", "USA", 4000.0, 200.0)
dict_data = airplane_to_dict.become_to_dict() # вернёт словарь, где ключи - названия атрибутов класса.
```
