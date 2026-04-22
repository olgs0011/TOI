import random


def get_parity_bits_count(data_len):
    """
    Рассчитываем количество контрольных бит (r) по формуле Хэмминга:
    2^r >= k + r + 1, где k - длина данных.
    """
    r = 0
    # Увеличиваем r, пока условие 2^r >= (все биты + 1) не будет выполнено
    while (2 ** r) < (data_len + r + 1):
        r += 1
    return r


def encode_with_visual(data_block):
    """
    Процесс превращения обычных данных в защищенный код Хэмминга.
    """
    k = len(data_block)  # Длина чистых данных (например, 4 бита)
    r = get_parity_bits_count(k)  # Сколько нужно проверочных бит (например, 3)
    total_len = k + r  # Общая длина блока (7 бит)

    # 1. РАССТАНОВКА БИТ ДАННЫХ
    # Создаем список-заготовку, заполненную прочерками
    res = ['_'] * total_len
    j = 0
    for i in range(1, total_len + 1):
        # Если позиция i НЕ является степенью двойки (1, 2, 4, 8...)
        # Математический трюк (i & (i - 1)) == 0 проверяет степень двойки
        if (i & (i - 1)) != 0:
            res[i - 1] = data_block[j]  # Ставим сюда бит данных
            j += 1

    print(f"\n--- Кодирование блока {data_block} ---")
    print(f"Заготовка (позиции 1,2,4... пусты): {' '.join(res)}")

    final_res = list(res)  # Создаем копию для заполнения контрольными битами

    # 2. ВЫЧИСЛЕНИЕ КОНТРОЛЬНЫХ БИТ (P1, P2, P4...)
    for i in range(r):
        pos = 2 ** i  # Определяем позицию бита: 1, 2, 4, 8...
        row_visual = []  # Для красивой печати "сетки" проверок
        ones_count = 0  # Счетчик единиц в зоне ответственности этого бита

        for idx in range(1, total_len + 1):
            # Проверяем, входит ли индекс idx в "зону влияния" бита pos
            # Это делается через побитовое И (AND)
            if idx & pos:
                row_visual.append('X')  # Визуально помечаем: этот бит проверяется
                # Если на этой позиции стоит '1' и это НЕ сам контрольный бит
                if (idx & (idx - 1)) != 0:
                    if res[idx - 1] == '1':
                        ones_count += 1  # Считаем единицы среди данных
            else:
                row_visual.append('.')  # Позиция не входит в зону ответственности

        # Правило четности: если единиц нечетно, ставим 1, чтобы стало четно
        p_bit = 1 if ones_count % 2 != 0 else 0
        final_res[pos - 1] = str(p_bit)  # Записываем результат в итоговую строку

        print(f"P{pos}: {' '.join(row_visual)} | '1' в данных: {ones_count} -> P{pos}={p_bit}")

    encoded_str = "".join(final_res)
    print(f"Результат кодирования: {encoded_str}")
    return encoded_str, r


def decode_with_visual(encoded_block, r):
    """
    Проверка полученного блока на ошибки и их исправление.
    """
    total_len = len(encoded_block)
    syndrome = 0  # "Синдром" - это адрес ошибки в десятичном виде

    print("\nПроцесс декодирования:")
    for i in range(r):
        pos = 2 ** i
        parity_sum = 0
        row_check = []

        # Снова проходим по зонам ответственности каждого контрольного бита
        for idx in range(1, total_len + 1):
            if idx & pos:
                row_check.append(encoded_block[idx - 1])
                if encoded_block[idx - 1] == '1':
                    parity_sum += 1  # Считаем вообще все единицы (данные + сам P)
            else:
                row_check.append('.')

        # Если сумма единиц четная (0, 2, 4...) - проверка пройдена
        is_valid = (parity_sum % 2 == 0)
        status = "верно" if is_valid else "НЕВЕРНО"

        # Если проверка провалена, прибавляем вес этой позиции к синдрому
        if not is_valid:
            syndrome += pos

        print(f"Проверка P{pos}: {' '.join(row_check)} | сумма 1: {parity_sum} -> {status}")

    # ИСПРАВЛЕНИЕ ОШИБКИ
    if syndrome > 0:
        print(f"\nОбнаружена ошибка на позиции: {syndrome}")
        block_list = list(encoded_block)
        # Инвертируем бит (0 на 1 или наоборот) по адресу синдрома
        block_list[syndrome - 1] = '1' if block_list[syndrome - 1] == '0' else '0'
        fixed_block = "".join(block_list)
        print(f"Исправленный блок: {fixed_block}")

        # Извлекаем чистые данные (пропускаем позиции степеней двойки)
        data = [fixed_block[i - 1] for i in range(1, total_len + 1) if (i & (i - 1)) != 0]
    else:
        print("\nОшибок не обнаружено.")
        data = [encoded_block[i - 1] for i in range(1, total_len + 1) if (i & (i - 1)) != 0]

    return "".join(data)


def main():
    # Точка входа в программу
    source = input("Введите последовательность (например, 1011): ")
    k_input = int(input("Длина блока (k): "))

    # Разбиваем длинную строку на кусочки по k символов
    blocks = [source[i:i + k_input] for i in range(0, len(source), k_input)]

    for b in blocks:
        # 1. КОДИРУЕМ
        encoded, r = encode_with_visual(b)

        # 2. ПОРТИМ (Моделируем помеху в канале связи)
        err_pos = random.randint(1, len(encoded))  # Выбираем случайную позицию
        corrupted_list = list(encoded)
        # Меняем бит на противоположный
        corrupted_list[err_pos - 1] = '1' if corrupted_list[err_pos - 1] == '0' else '0'
        corrupted = "".join(corrupted_list)

        print(f"\nМоделируем ошибку в позиции {err_pos}:")
        print(f"Блок с ошибкой: {corrupted}")

        # 3. ДЕКОДИРУЕМ И ИСПРАВЛЯЕМ
        decoded = decode_with_visual(corrupted, r)
        print(f"Восстановленные данные: {decoded}")
        print("=" * 40)


if __name__ == "__main__":
    main()