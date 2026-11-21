"""
Напишите декоратор count_calls, который подсчитывает количество вызовов функции.
Требования: счётчик должен храниться в атрибуте декорированной функции, увеличиваться при каждом вызове и быть независимым для разных декорированных функций.
"""
from functools import wraps


# Создаём декоратор, который принимает функцию.
def count_calls(func):

    # Сохраняет метаданные исходной функции, например её имя add, документацию и аннотации.
    @wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.call_count += 1         # увеличиваем счётчик на 1.
        return func(*args, **kwargs)    # Вызываем функцию и возвращаем её результат.

    wrapper.call_count = 0              # Создаём атрибут счётчика с начальным значением 0.

    # Возвращаем обёртку.
    return wrapper

@count_calls
def hello():
    return "Hello"

hello()
hello()
hello()
print(hello.call_count)


class TestDecorator:
    # Позитивный тест: проверяем начальное значение счётчика.
    def test_initial_count(self):

        @count_calls
        def hello():
            return "Hello"

        assert hello.call_count == 0


    # Позитивный тест: проверяем увеличение счётчика.
    def test_count_calls(self):

        @count_calls
        def hello():
            return "Hello"

        hello()
        hello()
        hello()

        assert hello.call_count == 3


    # Позитивный тест: проверяем независимость счётчиков.
    def test_independent_counters(self):

        @count_calls
        def hello():
            return 1

        @count_calls
        def goodbye():
            return 2

        hello()
        hello()
        goodbye()

        assert hello.call_count == 2
        assert goodbye.call_count == 1


    # Позитивный тест: проверяем возвращаемое значение.
    def test_return_value(self):

        @count_calls
        def _sum(a, b):
            return a + b

        assert _sum(2, 3) == 5
        assert _sum.call_count == 1


    # Позитивный тест: проверяем сохранение метаданных.
    def test_metadata(self):

        @count_calls
        def hello():
            return "Hello"

        assert hello.__name__ == "hello"

        @count_calls
        def goodbye():
            return "Hello"

        assert goodbye.__name__ == "goodbye"


    # Негативный тест: проверяем ошибку при отсутствии аргумента.
    def test_invalid_args(self):

        @count_calls
        def add(a, b):
            return a + b

        try:
            add(2)
        except TypeError:
            pass
        else:
            assert False, "Ожидалось исключение TypeError"

        # Счётчик увеличивается даже при ошибке.
        assert add.call_count == 1


    # Негативный тест: проверяем исключение внутри функции.
    def test_function_exception(self):

        @count_calls
        def divide(a, b):
            return a / b

        try:
            divide(10, 0)
        except ZeroDivisionError:
            pass
        else:
            assert False, "Ожидалось исключение ZeroDivisionError"

        # При неуспешном вызове счётчик также увеличивается.
        assert divide.call_count == 1