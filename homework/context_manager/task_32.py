"""
Напишите контекстный менеджер ValueContext, который принимает значение при создании и возвращает его через __enter__.
Пример:
with ValueContext(100) as value:
    print(value)
Ожидаемый результат:
100
Требования: поддерживать значения любых типов. После завершения контекста значение не должно изменяться самим контекстным менеджером.

"""
import pytest


class ValueContext:

    def __init__(self, value):
        self.value = value

    def __enter__(self):
        return self.value

    def __exit__(self, exc_type, exc_val, exc_tb):
        return False
"""
Объяснение:

Создаем класс ValueContext
Реализуем __init__ для того, чтобы при создании объекта мы добавили в объект value(в контекстный менеджер) для дальнейшей работы с ней
Реализуем __enter__ где вернется значение из value в as value при входе в контекстный менеджер
Между вызовами __enter__ и __exit__ будет выполнение тела контекстного менеджера
Реализуем __exit__ где будет возвращаться False - это значит мы не будем подавлять исключения
"""


class TestValueContext:

    # Позитивный тест: передаём целое число из условия.
    def test_value_context_integer(self):
        with ValueContext(100) as value:
            assert value == 100

    # Позитивный тест: передаём строку, проверяем требование: поддерживать значения любых типов.
    def test_value_context_string(self):
        with ValueContext("Hello") as value:
            assert value == "Hello"

    # Позитивный тест: передаём None, проверяем требование: поддерживать значения любых типов.
    def test_value_context_none(self):
        with ValueContext(None) as value:
            assert value is None

    # Позитивный тест: передаём список, проверяем требование: поддерживать значения любых типов.
    def test_value_context_list(self):
        numbers = [1, 2, 3]

        with ValueContext(numbers) as value:
            assert value is numbers

    # Проверяем, что значение сохраняется после выхода из контекста и не изменяется контекстным менеджером.
    def test_value_remains_after_context(self):
        context = ValueContext(100)

        with context as value:
            assert value == 100

        assert context.value == 100

    # Негативный тест: проверяем распространение исключения. Проверяем, что контекстный менеджер не подавляет исключение.
    def test_value_context_exception(self):
        context = ValueContext(100)

        with pytest.raises(ValueError, match="Error"):
            with context as value:
                raise ValueError("Error")

        assert context.value == 100