"""
Главный модуль приложения «Калькулятор».
Отвечает за взаимодействие с пользователем и сохранение истории.
"""
import calc_logic
import db_manager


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
        operation = input("Выберите операцию (+, -, *, /, **, sqrt): ").strip()
        if operation in valid_operations:
            return operation
        print("Ошибка: недопустимая операция.")


def perform_calculation():
    """Выполняет вычисление и сохраняет результат в БД."""
    operation = get_operation()
    num1 = get_number("Введите первое число: ")
    num2 = 0.0
    if operation != 'sqrt':
        num2 = get_number("Введите второе число: ")

    try:
        if operation == '+':
            result = calc_logic.add(num1, num2)
        elif operation == '-':
            result = calc_logic.subtract(num1, num2)
        elif operation == '*':
            result = calc_logic.multiply(num1, num2)
        elif operation == '/':
            result = calc_logic.divide(num1, num2)
        elif operation == '**':
            result = calc_logic.power(num1, num2)
        else:
            result = calc_logic.square_root(num1)

        # Формируем строку выражения
        if operation == 'sqrt':
            expression = f"sqrt({num1})"
        else:
            expression = f"{num1} {operation} {num2}"

        # Сохраняем в базу данных
        db_manager.save_record(expression, result)

        print(f"Результат: {result}")

    except ValueError as error:
        print(f"Ошибка вычисления: {error}")


def show_history():
    """Показывает последние 10 записей из истории."""
    history = db_manager.get_history(10)

    if not history:
        print("История пуста.")
        return

    print("\n--- История вычислений ---")
    for record in history:
        print(f"  [{record[3]}] {record[1]} = {record[2]}")


def main():
    print("=== Модульный Калькулятор v3.0 (с историей) ===")

    db_manager.init_db()

    while True:
        print("\n--- Меню ---")
        print("1. Выполнить вычисление")
        print("2. Показать историю (последние 10)")
        print("3. Очистить историю")
        print("0. Выход")

        choice = input("Выберите действие: ")

        if choice == '0':
            print("До свидания!")
            break
        elif choice == '1':
            perform_calculation()
        elif choice == '2':
            show_history()
        elif choice == '3':
            db_manager.clear_history()
            print("История очищена.")
        else:
            print("Неверный выбор. Попробуйте снова.")


if __name__ == "__main__":
    main()
