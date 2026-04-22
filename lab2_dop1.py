import random
import math


def encode_matrix(data, cols):
    rows = math.ceil(len(data) / cols)
    # Дополняем нулями до полной матрицы, если нужно
    padded_data = data.ljust(rows * cols, '0')

    matrix = []
    for i in range(rows):
        matrix.append(list(padded_data[i * cols: (i + 1) * cols]))

    print(f"\nКодирование (Матрица {rows}x{cols})")

    row_parities = []
    for r in range(rows):
        # Считаем четность строки
        p = sum(int(x) for x in matrix[r]) % 2
        row_parities.append(p)
        print(f"Строка {r}: {' '.join(matrix[r])} | P_row = {p}")

    col_parities = []
    col_str = "        " + " ".join(["--"] * cols)
    print(col_str)

    col_line = "P_col:  "
    for c in range(cols):
        p = sum(int(matrix[r][c]) for r in range(rows)) % 2
        col_parities.append(p)
        col_line += f"{p} "
    print(col_line)

    return matrix, row_parities, col_parities


def simulate_matrix_error(matrix):
    r = random.randint(0, len(matrix) - 1)
    c = random.randint(0, len(matrix[0]) - 1)
    matrix[r][c] = '1' if matrix[r][c] == '0' else '0'
    return r, c


def decode_matrix(matrix, old_row_p, old_col_p):
    rows = len(matrix)
    cols = len(matrix[0])

    bad_rows = []
    bad_cols = []

    print("\nПроверка (Декодирование)")

    # Проверка строк
    for r in range(rows):
        current_p = sum(int(x) for x in matrix[r]) % 2
        status = "OK" if current_p == old_row_p[r] else "ОШИБКА"
        if status == "ОШИБКА": bad_rows.append(r)
        print(f"Строка {r}: {' '.join(matrix[r])} | Контроль: {old_row_p[r]}, Сейчас: {current_p} -> {status}")

    # Проверка столбцов
    for c in range(cols):
        current_p = sum(int(matrix[r][c]) for r in range(rows)) % 2
        if current_p != old_col_p[c]:
            bad_cols.append(c)

    if bad_rows and bad_cols:
        err_r, err_c = bad_rows[0], bad_cols[0]
        print(f"\nРезультат: Ошибка найдена на пересечении строки {err_r} и столбца {err_c}")
        # Исправление
        matrix[err_r][err_c] = '1' if matrix[err_r][err_c] == '0' else '0'
        print(f"Бит на [{err_r}][{err_c}] исправлен!")
    else:
        print("\nОшибок не обнаружено.")

    return "".join(["".join(r) for r in matrix])


def main():
    source = input("Введите последовательность (0 и 1): ")
    c_size = int(input("Введите количество столбцов в матрице (например, 4): "))

    # 1. Кодирование
    matrix, r_p, c_p = encode_matrix(source, c_size)

    # 2. Ошибка
    err_r, err_c = simulate_matrix_error(matrix)
    print(f"\n!!! Внесена случайная ошибка в ячейку [{err_r}][{err_c}]")

    # 3. Декодирование
    result = decode_matrix(matrix, r_p, c_p)
    print(f"\nИтоговая последовательность: {result[:len(source)]}")


if __name__ == "__main__":
    main()