print("Калькулятор")

def plus(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Ошибка: делить на ноль нельзя"
    return a / b


def instruction():
    print("Команды: +, -, *, /")
    print("Для выхода напишите: q")


def main():
    while True:
        instruction()

        choice = input("Введите действие: ")

        if choice == "q":
            print("Выход из программы")
            break

        if choice not in ["+", "-", "*", "/"]:
            print("Напишите верное действие")
            continue

        a = float(input("Введите первое число: "))
        b = float(input("Введите второе число: "))

        if choice == "+":
            print("Результат:", plus(a, b))
        elif choice == "-":
            print("Результат:", subtract(a, b))
        elif choice == "*":
            print("Результат:", multiply(a, b))
        elif choice == "/":
            print("Результат:", divide(a, b))

        print()


main()
