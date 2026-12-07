"""Простой консольный калькулятор."""
import sys

OPERATIONS = {
    "+": lambda a, b: a + b,
    "-": lambda a, b: a - b,
    "*": lambda a, b: a * b,
    "/": lambda a, b: a / b,
    "**": lambda a, b: a ** b,
    "%": lambda a, b: a % b,
}


def calculate(a: float, operator: str, b: float) -> float:
    if operator not in OPERATIONS:
        raise ValueError(f"Неизвестная операция: {operator!r}")
    if operator == "/" and b == 0:
        raise ZeroDivisionError("Деление на ноль невозможно")
    return OPERATIONS[operator](a, b)


def parse_expression(expression: str):
    """Разбирает строку вида '2 + 3' или '2+3'."""
    parts = expression.replace(" ", "").split("+")
    return parts


def run(expression: str) -> float:
    """Выполняет вычисление по строке. Поддерживает одну операцию."""
    cleaned = expression.replace(" ", "")
    # ищем оператор (учитывая ** перед *)
    for op in ("**", "+", "-", "*", "/", "%"):
        if op in cleaned[1:]:  # не считаем минус в начале числа
            idx = cleaned.find(op, 1)
            left = cleaned[:idx]
            right = cleaned[idx + len(op):]
            return calculate(float(left), op, float(right))
    raise ValueError("Не удалось распознать выражение")


def main():
    print("=== Консольный калькулятор ===")
    print("Доступные операции: + - * / ** %")
    print("Для выхода введите 'q' или 'quit'")
    while True:
        try:
            expr = input("\nВведите выражение (например, 2 + 3): ").strip()
            if expr.lower() in ("q", "quit", "exit"):
                print("До встречи!")
                break
            result = run(expr)
            print(f"Результат: {result}")
        except ValueError as e:
            print(f"Ошибка ввода: {e}")
        except ZeroDivisionError as e:
            print(f"Ошибка: {e}")
        except Exception as e:
            print(f"Непредвиденная ошибка: {e}")


if __name__ == "__main__":
    main()
