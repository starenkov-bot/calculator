"""
Главный модуль приложения «Калькулятор».
Отвечает за взаимодействие с пользователем.
"""
import calc_logic


def get_number(prompt: str) -> float:
    """Запрашивает у пользователя число с обработкой ошибок."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Ошибка: введите корректное число!")


def get_operation() -> str:
    """Запрашивает операцию, пока не будет введена допустимая."""
    valid_operations = ['+', '-', '*', '/', '**', 'sqrt']
    while True:
        operation = input("Введите операцию (+, -, *, /, **, sqrt): ").strip()
        if operation in valid_operations:
            return operation
        print("Ошибка: недопустимая операция.")


def main():
    print("=== Модульный калькулятор v2.0 ===")

    operation = get_operation()
    number1 = get_number("Введите первое число: ")
    number2 = 0.0
    if operation != 'sqrt':
        number2 = get_number("Введите второе число: ")

    try:
        if operation == '+':
            result = calc_logic.add(number1, number2)
        elif operation == '-':
            result = calc_logic.subtract(number1, number2)
        elif operation == '*':
            result = calc_logic.multiply(number1, number2)
        elif operation == '/':
            result = calc_logic.divide(number1, number2)
        elif operation == '**':
            result = calc_logic.power(number1, number2)
        else:
            result = calc_logic.square_root(number1)

        print(f"Результат: {result}")

    except ValueError as error:
        print(f"Ошибка вычисления: {error}")


if __name__ == "__main__":
    main()
