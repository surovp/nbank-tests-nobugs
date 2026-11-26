"""
Напишите класс SimpleContext, который при входе выводит Entering context, а при выходе — Exiting context.
Пример использования:
with SimpleContext():
    print("Inside")
Ожидаемый вывод:
Entering context
Inside
Exiting context
Требования: реализовать __enter__ и __exit__. Проверить успешное выполнение и возникновение исключения внутри блока. Исключения подавлять нельзя.

"""
import pytest


class SimpleContext:
    def __enter__(self):
        print("Entering context")
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        print("Exiting context")

"""
Объяснение:

Создаем класс SimpleContext
Реализуем __enter__ где будет печататься Entering context при входе в контекстный менеджер
Между вызовами __enter__ и __exit__ будет выполнение тела контекстного менеджера
Реализуем __exit__ где будет печататься Exiting context при выходе из контекстного менеджера
"""


class TestSimpleContext:

    # Позитивный тест: проверяем вывод при успешном выполнении.
    # capsys — встроенная фикстура pytest, которая перехватывает вывод print().
    def test_context_success(self, capsys):
        with SimpleContext():
            print("Inside")

        expected = capsys.readouterr().out

        assert expected == (
            "Entering context\n"
            "Inside\n"
            "Exiting context\n"
        )

    # Негативный тест: проверяем, что исключение не подавляется.
    def test_context_exception(self, capsys):
        # pytest.raises() проверяет, что возникает ожидаемое исключение.
        with pytest.raises(ValueError, match="Error"):
            with SimpleContext():
                print("Inside")
                raise ValueError("Error")

        expected = capsys.readouterr().out

        assert expected == (
            "Entering context\n"
            "Inside\n"
            "Exiting context\n"
        )