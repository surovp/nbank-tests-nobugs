class Context:
    def __enter__(self):
        print("Enter")

    def __exit__(self, exc_type, exc_value, tb):
        print("Exit")

with Context() as context:
    print(context)


"""
Вывод

Enter
None
Exit
"""

"""
1. При вызове with Context() as context: срабатывает __enter__ где печатается None, в as context попадет None, тк __enter__ ничего не возвращает
2. Печатаем содержимое context т.е None
3. Вызывается __exit__ и печатает Exit
"""