"""Практическая работа 4, вариант 10."""
import textwrap
import numpy as np

def read_int(prompt, min_value=None, max_value=None):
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
        if max_value is not None and value > max_value:
            print(f"Ошибка: число должно быть не больше {max_value}.")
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
            print("Работа программы завершена.")
            break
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

def fill_manually(state):
    """Заполняет массив значениями, введёнными пользователем."""
    rows, cols = state["rows"], state["cols"]
    array = np.zeros((rows, cols), dtype=int)
    for i in range(rows):
        for j in range(cols):
            array[i, j] = read_int(f"Элемент [{i}][{j}]: ")
    state["array"] = array
    print("Массив создан вручную.")

def fill_randomly(state):
    """Заполняет массив случайными числами от 0 до 100."""
    shape = (state["rows"], state["cols"])
    state["array"] = np.random.randint(0, 101, size=shape)
    print("Массив заполнен случайными целыми числами от 0 до 100.")

def create_array(state):
    """Пункт 2. Создание массива: вручную, автоматически или назад."""
    if state["rows"] == 0:
        print("Сначала задайте размер массива (пункт 1).")
        return
    while True:
        print()
        print("--- Создание массива ---")
        print("1. Вручную")
        print("2. Автоматически")
        print("3. Назад")
        choice = input("Выберите вариант: ").strip()
        if choice == "1":
            fill_manually(state)
            return
        if choice == "2":
            fill_randomly(state)
            return
        if choice == "3":
            return
        print("Ошибка: введите число от 1 до 3.")

def format_array(array):
    """Возвращает массив в виде выровненного текста."""
    width = max(len(str(x)) for x in array.flat)
    return "\n".join(
        "  ".join(str(x).rjust(width) for x in row) for row in array
    )

def show_array(state):
    """Пункт 3. Выводит созданный массив на экран."""
    array = state["array"]
    if array is None:
        print("Массив ещё не создан (пункт 2).")
        return
    rows, cols = array.shape
    print(f"Массив {rows} x {cols} (строк x столбцов):")
    print(format_array(array))
