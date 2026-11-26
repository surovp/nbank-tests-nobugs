class Context:
    def __init__(self):
        print("Init")

    def __enter__(self):
        print("Enter")
        return self

    def __exit__(self, exc_type, exc_value, tb):
        print("Exit")

context = Context()

print("A")

with context:
    print("B")

print("C")

with context:
    print("D")

"""
Init
A
Enter
B
Exit
C
Enter
D
Exit
"""

"""
1. context = Context() при оздании объекта срабатывает __init__ где печатаеnся Init
2. Далее печатается А, потому что ещё не объявлен контекст менеджер
3. При вызове with context заходим в блок enter и печатаем Enter
4. Переходим в тело with и печатаем B
5. Выходим из with и заходим в блок __exit__ где печатаем Exit
6. Печатаем С, тк принт вне контекстных менеджеров
7. При вызове второго with context заходим в блок enter и печатаем Enter
8. Переходим в тело with и печатаем D
9. Выходим из with и заходим в блок __exit__ где печатаем Exit
"""
