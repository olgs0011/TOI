import math


def get_monotone_code(l):
    """Монотонный код для длины l"""
    if l <= 0: return ""
    bin_l = bin(l)[2:]
    return '1' * (len(bin_l) - 1) + '0' + bin_l[1:]


def lz77_compress(text, window_size):
    n = len(text)
    current_pos = 0  # Текущая позиция в тексте
    total_bits = 0
    step = 0

    print(
        f"{'Шаг':<4} | {'Флаг':<4} | {'Строка':<12} | {'d (N)':<10} | {'l':<2} | {'Кодовая последовательность':<22} | {'Биты'}")
    print("-" * 110)

    while current_pos < n:
        best_d_val = -1  # Расстояние до совпадения
        max_l = 0

        # Поиск самого длинного совпадения в пределах окна
        limit = min(current_pos, window_size)
        for d in range(1, limit + 1):
            l = 0
            # Проверяем совпадение символов
            while (current_pos + l < n and
                   text[current_pos - d + l] == text[current_pos + l]):
                l += 1
                # Ограничение: совпадение не должно выходить за текущую позицию
                if current_pos - d + l >= current_pos: break

            if l > max_l:
                max_l = l
                best_d_val = d

        # Если нашли совпадение (флаг 1)
        if max_l > 0:
            match_str = text[current_pos: current_pos + max_l]
            encoded_d = best_d_val - 1  # Кодируем (расстояние - 1)

            # Количество бит для d вычисляется на основе (N-1)
            # Для N=8 это (8-1).bit_length() = 3 бита (числа 0-7)
            d_bit_len = (current_pos - 1).bit_length() if current_pos > 1 else 1
            d_bin = bin(encoded_d)[2:].zfill(d_bit_len)

            l_code = get_monotone_code(max_l)
            step_bits = 1 + d_bit_len + len(l_code)

            print(
                f"{step:<4} | 1    | {match_str:<12} | {encoded_d:<2}({current_pos:<2}) | {max_l:<2} | 1 {d_bin} {l_code:<14} | {step_bits}")
            current_pos += max_l

        # Если совпадения нет (флаг 0)
        else:
            char = text[current_pos]
            step_bits = 9  # 1 бит флага + 8 бит ASCII
            print(f"{step:<4} | 0    | {char:<12} | {'-':<10} | 0  | 0 bin({char}){'':<11} | 9")
            current_pos += 1

        total_bits += step_bits
        step += 1

    print("-" * 110)
    print(f"Итого битов: {total_bits}")

if __name__ == "__main__":
    phrase = "IF_WE_CANNOT_DO_AS_WE_WOULD_WE_SHOULD_DO_AS_WE_CAN" # can_you_can_a_can_as_a_canner_can_can_a_can?
    lz77_compress(phrase, 100)