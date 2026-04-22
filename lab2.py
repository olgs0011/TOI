import random


def get_parity_bits_count(data_len):
    r = 0
    while (2 ** r) < (data_len + r + 1):
        r += 1
    return r


def encode_with_visual(data_block):
    k = len(data_block)
    r = get_parity_bits_count(k)
    total_len = k + r

    # 1. Расстановка бит данных (прочерки "_" на местах степеней двойки)
    res = ['_'] * total_len
    j = 0
    for i in range(1, total_len + 1):
        if (i & (i - 1)) != 0:
            res[i - 1] = data_block[j]
            j += 1

    print(f"\n--- Кодирование блока {data_block} ---")
    print(f"Заготовка (позиции 1,2,4... пусты): {' '.join(res)}")

    final_res = list(res)

    # 2. Визуализация проверок (сетка с X)
    for i in range(r):
        pos = 2 ** i
        row_visual = []
        ones_count = 0

        for idx in range(1, total_len + 1):
            if idx & pos:
                # Ставим X на всех позициях, входящих в зону ответственности P_pos
                row_visual.append('X')
                # Считаем единицы только в данных (пропускаем позиции самих контрольных бит)
                if (idx & (idx - 1)) != 0:
                    if res[idx - 1] == '1':
                        ones_count += 1
            else:
                row_visual.append('.')

        p_bit = 1 if ones_count % 2 != 0 else 0
        final_res[pos - 1] = str(p_bit)

        print(f"P{pos}: {' '.join(row_visual)} | '1' в данных: {ones_count} -> P{pos}={p_bit}")

    encoded_str = "".join(final_res)
    print(f"Результат кодирования: {encoded_str}")
    return encoded_str, r


def decode_with_visual(encoded_block, r):
    total_len = len(encoded_block)
    syndrome = 0

    print("\nПроцесс декодирования:")
    for i in range(r):
        pos = 2 ** i
        parity_sum = 0
        row_check = []

        for idx in range(1, total_len + 1):
            if idx & pos:
                row_check.append(encoded_block[idx - 1])
                if encoded_block[idx - 1] == '1':
                    parity_sum += 1
            else:
                row_check.append('.')

        # Проверка четности (сумма 1 должна быть четной: 0, 2, 4...)
        is_valid = (parity_sum % 2 == 0)
        status = "верно" if is_valid else "НЕВЕРНО"
        if not is_valid:
            syndrome += pos

        print(f"Проверка P{pos}: {' '.join(row_check)} | сумма 1: {parity_sum} -> {status}")

    if syndrome > 0:
        print(f"\nОбнаружена ошибка на позиции: {syndrome}")
        block_list = list(encoded_block)
        # Инвертируем ошибочный бит
        block_list[syndrome - 1] = '1' if block_list[syndrome - 1] == '0' else '0'
        fixed_block = "".join(block_list)
        print(f"Исправленный блок: {fixed_block}")
        # Вырезаем только данные (не степени двойки)
        data = [fixed_block[i - 1] for i in range(1, total_len + 1) if (i & (i - 1)) != 0]
    else:
        print("\nОшибок не обнаружено.")
        data = [encoded_block[i - 1] for i in range(1, total_len + 1) if (i & (i - 1)) != 0]

    return "".join(data)


def main():
    source = input("Введите последовательность: ")
    k_input = int(input("Длина блока (k): "))

    # Разбиение без дополнения нулями
    blocks = [source[i:i + k_input] for i in range(0, len(source), k_input)]

    for b in blocks:
        # Кодируем (k определяется автоматически для каждого блока)
        encoded, r = encode_with_visual(b)

        # Вносим случайную ошибку (в данные или контрольный бит)
        err_pos = random.randint(1, len(encoded))
        corrupted_list = list(encoded)
        corrupted_list[err_pos - 1] = '1' if corrupted_list[err_pos - 1] == '0' else '0'
        corrupted = "".join(corrupted_list)

        print(f"\nМоделируем ошибку в позиции {err_pos}:")
        print(f"Блок с ошибкой: {corrupted}")

        # Декодируем и исправляем
        decoded = decode_with_visual(corrupted, r)
        print(f"Восстановленные данные: {decoded}")
        print("=" * 40)


if __name__ == "__main__":
    main()





