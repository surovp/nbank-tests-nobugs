class Context:
    def __init__(self):
        print("A")          # Вызывается при создании объекта класса.

    def __enter__(self):
        print("B")          # Начинается блок with, вызывается __enter__
        return self

    def __exit__(self, exc_type, exc_value, tb):
        print("C")

print("D")

with Context():
    print("E")

print("F")


"""
Вывод:
D
A
B
E
C
F
"""

"""
1. Печатается D, тк сам менеджер ещё не создан
2. При создании Context() вызывается __init__ и печатает A
3. Начинается блок with, вызывается __enter__ и печатает В
4. Начинается тело with, печатаем Е
5. Блок with завершается, печатаем С
6. Вызывается печать последнего принта F
"""