"""
Напишите параметризованный декоратор validate_types, который проверяет типы переданных аргументов.
Требования: проверять количество позиционных аргументов, проверять их типы и выводить понятное сообщение об ошибке.
Для этой задачи считать bool неподходящим значением, если ожидается int. Поддержка именованных аргументов необязательна.
"""

from functools import wraps


# Создаём параметризованный декоратор, принимающий ожидаемые типы.
def validate_types(*expected_types):

    # Создаём декоратор, который принимает исходную функцию.
    def decorator(func):

        # Сохраняет метаданные исходной функции, например её имя add, документацию и аннотации.
        @wraps(func)
        def wrapper(*args):

            # Проверяем количество переданных аргументов.
            if len(args) != len(expected_types):
                raise TypeError(
                    f"Ожидалось {len(expected_types)} аргументов, "
                    f"получено {len(args)}"
                )

            # Перебираем индексы переданных аргументов.
            for i in range(len(args)):

                # Получаем аргумент и ожидаемый тип по индексу.
                arg = args[i]
                expected_type = expected_types[i]

                # Проверяем совпадение типов.
                if type(arg) is not expected_type:
                    raise TypeError(
                        f"Аргумент {i + 1}: ожидался тип "
                        f"{expected_type.__name__}, "
                        f"получен {type(arg).__name__}"
                    )

            # Если проверки пройдены, вызываем исходную функцию.
            return func(*args)

        # Возвращаем обёртку.
        return wrapper

    # Возвращаем декоратор.
    return decorator


# Применяем декоратор с ожидаемыми типами int, int.
@validate_types(int, int)
def add(a, b):
    return a + b




class TestDecorator:
    # Позитивный тест: корректные типы аргументов.
    def test_valid_types(self):

        @validate_types(int, int)
        def add(a, b):
            return a + b

        assert add(2, 3) == 5


    # Позитивный тест: разные ожидаемые типы.
    def test_different_types(self):

        @validate_types(str, int)
        def repeat(text, count):
            return text * count

        assert repeat("Hi", 3) == "HiHiHi"



    # Негативный тест: неправильный тип первого аргумента.
    def test_invalid_first_arg(self):

        @validate_types(int, int)
        def add(a, b):
            return a + b

        try:
            add("2", 3)
        except TypeError as error:
            assert "Аргумент 1" in str(error)
        else:
            assert False, "Ожидалось исключение TypeError"


    # Негативный тест: неправильный тип второго аргумента.
    def test_invalid_second_arg(self):

        @validate_types(int, int)
        def add(a, b):
            return a + b

        try:
            add(2, "3")
        except TypeError as error:
            assert "Аргумент 2" in str(error)
        else:
            assert False, "Ожидалось исключение TypeError"


    # Негативный тест: недостаточно аргументов.
    def test_missing_args(self):

        @validate_types(int, int)
        def add(a, b):
            return a + b

        try:
            add(2)
        except TypeError as error:
            assert "Ожидалось 2 аргументов" in str(error)
        else:
            assert False, "Ожидалось исключение TypeError"


    # Негативный тест: больше двух аргументов.
    def test_extra_args(self):

        @validate_types(int, int)
        def add(a, b):
            return a + b

        try:
            add(2, 3, 4)
        except TypeError as error:
            assert "Ожидалось 2 аргументов" in str(error)
        else:
            assert False, "Ожидалось исключение TypeError"


    # Негативный тест: bool вместо int.
    def test_bool_instead_of_int(self):

        @validate_types(int, int)
        def add(a, b):
            return a + b

        try:
            add(True, 3)
        except TypeError as error:
            assert "получен bool" in str(error)
        else:
            assert False, "Ожидалось исключение TypeError"