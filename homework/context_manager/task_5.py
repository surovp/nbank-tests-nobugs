class Context:
    def __enter__(self):
        print("Enter")
        return self

    def __exit__(self, exc_type, exc_value, tb):
        print(exc_type.__name__ if exc_type else None)
        print(exc_value)

with Context():
    print("Inside")
    raise ValueError("Invalid")

"""
Enter
Inside
ValueError
Invalid
Traceback ValueError: Invalid
"""

"""
1. При вызове with context заходим в блок enter и печатаем Enter
2. Переходим в тело with и печатаем Inside
3. В теле возникает исключение, выполнение блока прерывается и мы переходим в блок exit
4. В первом принте условие, печатаем тип Исключения если есть ext_type, сейчас там ValueError, поэтому условие сработает
5. Печатаем значение в Исключении - Invalid
6. Выводим ошибку Traceback ValueError: Invalid
"""