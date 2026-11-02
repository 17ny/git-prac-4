"""Практическая работа 4, вариант 10."""
import textwrap
import numpy as np

def read_int(prompt, min_value=None):
    """Запрашивает целое число, пока не будет введено корректное."""
    while True:
        text = input(prompt).strip()
        try:
            value = int(text)
        except ValueError:
            print("Ошибка: нужно ввести целое число.")
            continue
        if min_value is not None and value < min_value:
            print(f"Ошибка: число должно быть не меньше {min_value}.")
            continue
        return value

def print_menu():
    """Выводит главное меню."""
    print()
    print("=== Главное меню ===")
    print("1. Ввод размера массива")
    print("2. Создание массива")
    print("3. Просмотр созданного массива")
    print("4. Выполнение функций")
    print("5. Выход")

def main():
    """Главный цикл программы."""
    state = {"rows": 0, "cols": 0, "array": None}
    while True:
        print_menu()
        choice = input("Выберите пункт меню: ").strip()
        if choice == "1":
            input_size(state)
        elif choice == "2":
            create_array(state)
        elif choice == "3":
            show_array(state)
        elif choice == "4":
            run_functions(state)
        elif choice == "5":
            print("Выход пока не реализован.")
        else:
            print("Ошибка: такого пункта меню нет. Введите число от 1 до 5.")

if __name__ == "__main__":
    main()

def input_size(state):
    """Пункт 1. Запрашивает размер массива (ширину и высоту)."""
    print("--- Ввод размера массива ---")
    cols = read_int("Элементов по ширине (столбцов): ", min_value=1)
    rows = read_int("Элементов по высоте (строк): ", min_value=1)
    state["rows"], state["cols"] = rows, cols
    state["array"] = None
    print(f"Размер задан: {rows} x {cols} (строк x столбцов).")
