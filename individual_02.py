from functools import reduce
from operator import add, mul, sub, truediv


def evaluate(*args, **kwargs):
    if kwargs.keys() - {"op"}:
        raise ValueError("Допустима только настройка op")

    operation = kwargs.get("op", "add")
    operations = {"add": add, "sub": sub, "mul": mul, "div": truediv}
    if not args or not isinstance(operation, str) or operation not in operations:
        return None

    for value in args:
        if type(value) not in (int, float):
            raise TypeError("Ожидаются int или float, кроме bool")
        if not -10 ** 6 <= value <= 10 ** 6:
            raise ValueError("Модуль числа не должен превышать 10 ** 6")

    return reduce(operations[operation], args)


def main():
    print("Сложение:", evaluate(2, 3, 5))
    print("Вычитание:", evaluate(20, 2, 5, op="sub"))
    print("Умножение:", evaluate(3, -2, 4, op="mul"))
    print("Деление:", evaluate(20, 2, 5, op="div"))
    print("Один аргумент:", evaluate(7, op="mul"))
    print("Без аргументов:", evaluate())
    print("Неизвестная операция:", evaluate(2, 3, op="pow"))
    try:
        evaluate(20, 2, 0, op="div")
    except ZeroDivisionError as error:
        print(type(error).__name__)


if __name__ == "__main__":
    main()
