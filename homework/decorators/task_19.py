# Задача 19. Логирование вызовов
"""
Нужно написать декоратор log_calls, который выводит информацию о вызове функции: её имя, аргументы и результат.
При этом декоратор должен возвращать результат исходной функции и сохранять её метаданные.
"""

from functools import wraps

# Создаём декоратор, который принимает функцию.
def log_calls(func):


    # Сохраняет метаданные исходной функции, например её имя add, документацию и аннотации.
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Name {func.__name__}")  # Выводим имя вызываемой функции.
        print(f"Args: {args}")          # Выводим позиционные аргументы.
        print(f"Kwargs: {kwargs}")      # Выводим именованные аргументы.
        result = func(*args, **kwargs)  # Вызываем исходную функцию и сохраняем её результат.
        print(f"Result: {result}")      # Выводим полученный результат.

        # Возвращаем результат исходной функции.
        return result

    # Возвращаем обёртку.
    return wrapper


# Применяем декоратор к функции сложения.
@log_calls
def add(a, b):
    return a + b

class TestDecorator:
    # Позитивный тест: проверяем сохранение имени функции.
    def test_log_calls_metadata(self):
        assert add.__name__ == "add"


    # Позитивный тест: проверяем позиционные аргументы и результат.
    def test_log_calls_args(self, capsys):
        result = add(2, 3)

        # нужен, чтобы получить текст, который функция вывела через print(), и проверить его в тесте.
        output = capsys.readouterr().out

        assert result == 5
        assert "Name add" in output
        assert "Args: (2, 3)" in output
        assert "Kwargs: {}" in output
        assert "Result: 5" in output


    # Позитивный тест: проверяем именованные аргументы.
    def test_log_calls_kwargs(self, capsys):
        result = add(a=4, b=6)

        output = capsys.readouterr().out

        assert result == 10
        assert "Args: ()" in output
        assert "Kwargs: {'a': 4, 'b': 6}" in output


    # Негативный тест: передаём недостаточно аргументов.
    def test_log_calls_invalid_args(self):
        try:
            add(2)
        except TypeError:
            pass
        else:
            assert False, "Ожидалось исключение TypeError"

    # Негативный тест: передаём аргументы неправильного типа.
    def test_log_calls_invalid_types(self):
        try:
            add(2, "3")
        except TypeError:
            pass
        else:
            assert False, "Ожидалось исключение TypeError"