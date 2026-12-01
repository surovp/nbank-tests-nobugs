"""
Напишите классовый контекстный менеджер IgnoreExceptions, который принимает один или несколько типов исключений и подавляет только их.
Пример:
with IgnoreExceptions(ValueError, KeyError):
    raise ValueError("Invalid")

print("Continue")
Требования: использовать информацию, переданную в __exit__. Поддерживать подклассы указанных исключений. Остальные исключения должны распространяться наружу.
"""
import pytest


class IgnoreExceptions:

    def __init__(self, *exception_type):            # *exceptions позволяет передать любое количество типов исключений.
        self.exception_type = exception_type

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        return True if exc_type is not None and issubclass(exc_type, self.exception_type) else False

"""
Объяснение:

Создаем класс IgnoreExceptions
Реализуем __init__ для того, чтобы при создании объекта мы распаковали в него переданные значения типов исключений
Реализуем __enter__ который просто отвечает за вход в контекстный менеджер
Между вызовами __enter__ и __exit__ будет выполнение тела контекстного менеджера
В блоке __exit__ проверяем, что переданный тип не None и что переданный класс является подклассом или классом указанных исключений
если все проверки выполнились, то подавляем исключение, если нет, то выбрасываем трейс
"""

class TestIgnoreExceptions:

    # Позитивный тест: Проверяем подавление ValueError через условие в __enter__.
    def test_ignore_value_error(self):
        with IgnoreExceptions(ValueError, KeyError):
            raise ValueError("Invalid")

    # Позитивный тест: Проверяем подавление KeyError как второго значения через условие в __enter__.
    def test_ignore_key_error(self):
        with IgnoreExceptions(ValueError, KeyError):
            raise KeyError("Missing")

    # Позитивный тест: подавляем подкласс указанного исключения.
    def test_ignore_exception_subclass(self):
        with IgnoreExceptions(OSError):
            raise FileNotFoundError("File not found")

    # Позитивный тест: проверяем выполнение кода после подавления ValueError в контекстном менеджере.
    def test_continue_after_ignored_exception(self):
        executed = False

        with IgnoreExceptions(ValueError):
            raise ValueError("Invalid")

        executed = True

        assert executed is True

    # Позитивный тест: проверяем работу без исключений, когда ничего не подавляем.
    def test_without_exception(self):
        executed = False

        with IgnoreExceptions(ValueError, KeyError):
            executed = True

        assert executed is True

    # Негативный тест: Проверяем, что не подавляем класс исключения, который не указан в ожидаемых.
    def test_do_not_ignore_other_exception(self):
        with pytest.raises(TypeError, match="Wrong type"):
            with IgnoreExceptions(ValueError, KeyError):
                raise TypeError("Wrong type")

    # Негативный тест: Проверяем, что подавление не сработает на подкласс, который не относится к ожидаемым классам.
    def test_do_not_ignore_unrelated_subclass(self):
        with pytest.raises(FileNotFoundError):
            with IgnoreExceptions(ValueError, KeyError):
                raise FileNotFoundError("File not found")