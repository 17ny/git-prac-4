"""Практическая работа 4, вариант 10."""
import textwrap
import numpy as np

def read_int(prompt):
    return int(input(prompt))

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

