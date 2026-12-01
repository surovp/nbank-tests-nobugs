class Context:
    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, tb):
        print("Exit")
        return True

with Context():
    print("A")
    raise ValueError("Error")
    print("B")

print("C")

"""
A
Exit
C
"""

"""
1. При объявлении with Context() переходим в блок __enter__, но тк там ничего нет и он возвращает сам себя, идём дальше в тело контекст
2. Печатаем А
3. В теле возникает исключение, выполнение блока прерывается и мы переходим в блок exit, print(B) не выполнится
4. В __exit_ передаются данные об исключении тип, значение и трейс
5. Печатаем Exit 
6. __exit__  возвращает True, тем самым подавляем Исключение и не останавливаем выполнение программы
7. Печатаем С
"""