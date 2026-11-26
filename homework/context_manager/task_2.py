class Context:
    def __init__(self):
        self.value = 10

    def __enter__(self):
        return self.value * 3

    def __exit__(self, exc_type, exc_value, tb):
        print("Exit")

with Context() as value:
    print(value)
    value += 5
    print(value)

print(value)


"""
Вывод
30
35
Exit
35
"""

"""
1. При создании объекта Context() Сначала создается self.value = 10
2. Далее когда доходим as value: срабатывает __enter__ self.value * 3 и возвращает 30, это значение и записывается в переменную value:
3. 12 строчка, печатает 30
4. value += 5 30 + 5
5. Второй принт печатает 35
6. Вызывается __exit__ и печатает Exit
7. Вызывается третий принт и печатает 35
"""

