"""
Напишите класс EntryCounter, который подсчитывает количество успешных входов в контекст.
Пример:
counter = EntryCounter()

with counter:
    pass

with counter:
    pass

print(counter.count)
Ожидаемый результат:
2
Требования: один экземпляр должен поддерживать повторное последовательное использование. Счётчик должен быть доступен через атрибут count.

"""
import pytest


class EntryCounter:

    def __init__(self):
        self.count = 0

    def __enter__(self):
        self.count += 1
        return self.count

    def __exit__(self, exc_type, exc_value, tb):
        return False

"""
Объяснение:

Создаем класс EntryCounter
Реализуем __init__ для того, чтобы при создании объекта мы добавили в объект(в контекстный менеджер) value=0 для дальнейшей работы с ней
Реализуем __enter__ где будем прибавлять +1 в value, каждый раз при входе в __enter__, в as value будем передавать получившееся значение
Между вызовами __enter__ и __exit__ будет выполнение тела контекстного менеджера
Реализуем __exit__ где будет возвращаться False - это значит мы не будем подавлять исключения
"""

class TestEntryCounter:

    # Позитивный тест: проверяем начальное значение счётчика.
    def test_initial_count(self):
        counter = EntryCounter()

        assert counter.count == 0

    # Позитивный тест: проверяем увеличение счётчика при входе.
    def test_single_entry(self):
        counter = EntryCounter()

        with counter:
            pass

        assert counter.count == 1

    # Позитивный тест: проверяем повторное использование объекта.
    def test_multiple_entries(self):
        counter = EntryCounter()

        with counter:
            pass

        with counter:
            pass

        assert counter.count == 2

    # Проверяем, что счётчик не сбрасывается при повторном использовании.
    def test_count_is_not_reset(self):
        counter = EntryCounter()

        with counter:
            pass

        assert counter.count == 1

        with counter:
            pass

        assert counter.count == 2

    # Проверяем значение, которое возвращается через as.
    def test_enter_returns_count(self):
        counter = EntryCounter()

        with counter as value:
            assert value == 1

        with counter as value:
            assert value == 2

    # Негативный тест: проверяем, что исключение не подавляется.
    def test_exception_inside_context(self):
        counter = EntryCounter()

        with pytest.raises(ValueError, match="Error"):
            with counter:
                raise ValueError("Error")

        assert counter.count == 1

    # Проверяем, что после исключения объект можно использовать повторно.
    def test_reuse_after_exception(self):
        counter = EntryCounter()

        with pytest.raises(ValueError):
            with counter:
                raise ValueError("Error")

        with counter:
            pass

        assert counter.count == 2