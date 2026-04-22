import os
import struct
from typing import List, Tuple


def enhanced_rle_encode(data: bytes) -> bytes:
    """
    Улучшенное RLE-кодирование:
    - Для повторяющихся байтов: [положительный счетчик][байт]
    - Для неповторяющихся: [отрицательный счетчик][байт1][байт2]...
    Счетчик: 1 байт со знаком (от -128 до 127)
    """
    if not data:
        return b""

    encoded = bytearray()
    i = 0
    n = len(data)

    print("=" * 60)
    print("ПРОЦЕСС КОДИРОВАНИЯ:")
    print("=" * 60)

    while i < n:
        # Найдем последовательность одинаковых байтов
        repeat_count = 1
        while i + repeat_count < n and data[i + repeat_count] == data[i] and repeat_count < 127:
            repeat_count += 1

        # Если нашли 3 или более одинаковых байтов подряд - кодируем как повторение
        if repeat_count >= 3:
            encoded.append(repeat_count)  # положительный счетчик
            encoded.append(data[i])
            print(f"  Повторение: байт 0x{data[i]:02X} повторяется {repeat_count} раз")
            print(f"    -> Код: [0x{repeat_count:02X}][0x{data[i]:02X}]")
            i += repeat_count
        else:
            # Ищем последовательность разных байтов
            # Начинаем с текущей позиции и идем до тех пор, пока не встретим 3 одинаковых
            non_repeat_start = i
            non_repeat_count = 0

            while i + non_repeat_count < n and non_repeat_count < 127:
                # Проверим, не начинается ли здесь повторение из 3+ байтов
                if i + non_repeat_count + 2 < n:
                    if (data[i + non_repeat_count] == data[i + non_repeat_count + 1] ==
                            data[i + non_repeat_count + 2]):
                        # Нашли начало повторения, останавливаемся
                        break
                non_repeat_count += 1

            if non_repeat_count > 0:
                # Кодируем как неповторяющуюся последовательность
                encoded.append(-non_repeat_count & 0xFF)  # отрицательный счетчик
                encoded.extend(data[i:i + non_repeat_count])

                # Выводим последовательность разных байтов
                bytes_str = " ".join([f"0x{b:02X}" for b in data[i:i + non_repeat_count]])
                print(f"  Неповторяющиеся: {non_repeat_count} байт: {bytes_str}")
                print(f"    -> Код: [0x{(-non_repeat_count & 0xFF):02X}] + {non_repeat_count} байт данных")

                i += non_repeat_count

    print("=" * 60)
    return bytes(encoded)


def enhanced_rle_decode(encoded: bytes) -> bytes:
    decoded = bytearray()
    i = 0
    n = len(encoded)

    while i < n:
        # Читаем байт счетчика и интерпретируем его как число со знаком (от -128 до 127)
        raw_count = encoded[i]
        i += 1

        # Превращаем беззнаковое 0..255 в знаковое -128..127
        count = raw_count if raw_count < 128 else raw_count - 256

        if count == 0:
            continue

        if count > 0:  # Положительный счетчик: повторение одного байта
            if i < n:
                byte_val = encoded[i]
                i += 1
                decoded.extend([byte_val] * count)
        else:  # Отрицательный счетчик: блок разных байтов
            count = abs(count)  # Берем модуль (сколько байтов нужно прочитать)
            if i + count <= n:
                sequence = encoded[i:i + count]
                decoded.extend(sequence)
                i += count
    return bytes(decoded)


def bytes_to_hex_string(data: bytes, bytes_per_line: int = 16) -> str:
    """Форматирует байты в красивую hex-строку"""
    lines = []
    for i in range(0, len(data), bytes_per_line):
        chunk = data[i:i + bytes_per_line]
        hex_str = " ".join([f"{b:02X}" for b in chunk])
        ascii_str = "".join([chr(b) if 32 <= b < 127 else "." for b in chunk])
        lines.append(f"{i:04X}: {hex_str:<{bytes_per_line * 3}}  {ascii_str}")
    return "\n".join(lines)


def analyze_data(data: bytes) -> None:
    """Анализирует данные и показывает статистику"""
    print("\n" + "=" * 60)
    print("АНАЛИЗ ДАННЫХ:")
    print("=" * 60)

    # Подсчет повторений
    repeat_patterns = {}
    i = 0
    while i < len(data):
        repeat_count = 1
        while i + repeat_count < len(data) and data[i + repeat_count] == data[i]:
            repeat_count += 1

        if repeat_count >= 2:
            byte_val = data[i]
            if repeat_count not in repeat_patterns:
                repeat_patterns[repeat_count] = []
            repeat_patterns[repeat_count].append(f"0x{byte_val:02X}")

        i += max(1, repeat_count)

    if repeat_patterns:
        print("Обнаружены повторения:")
        for count in sorted(repeat_patterns.keys(), reverse=True):
            bytes_list = repeat_patterns[count]
            if len(bytes_list) > 5:
                print(f"  {count} повторений: {', '.join(bytes_list[:5])}... (всего {len(bytes_list)} байтов)")
            else:
                print(f"  {count} повторений: {', '.join(bytes_list)}")
    else:
        print("Повторяющихся последовательностей не обнаружено")

    print("=" * 60)


def main():
    """Основная функция программы"""
    print("╔══════════════════════════════════════════════════════════╗")
    print("║         УЛУЧШЕННОЕ RLE-КОДИРОВАНИЕ (Enhanced RLE)        ║")
    print("╚══════════════════════════════════════════════════════════╝")

    # Пример 1: Простые данные с повторениями
    print("\n" + "═" * 60)
    print("ПРИМЕР 1: Данные с явными повторениями")
    print("═" * 60)

    # input_data = b"AAAABBBBCCCCDDDD" + b"ABCD" * 3 + b"X" * 10 + b"YZ"
    input_data = b"AAAAABBBCCCCCCDDDD" + b"ABCDEF" + b"X" * 8 + b"YZ"

    print("\n1) ВХОДНЫЕ ДАННЫЕ:")
    print(f"   Текстовая форма: {input_data}")
    print("\n   HEX-представление:")
    print(bytes_to_hex_string(input_data, 8))

    analyze_data(input_data)

    # Кодирование
    encoded = enhanced_rle_encode(input_data)

    # Декодирование
    decoded = enhanced_rle_decode(encoded)

    print("\n2) РЕЗУЛЬТАТЫ:")
    print("   Закодированные данные:")
    print(bytes_to_hex_string(encoded, 8))

    print("\n3) СРАВНЕНИЕ РАЗМЕРОВ:")
    original_size = len(input_data)
    encoded_size = len(encoded)
    compression_ratio = (1 - encoded_size / original_size) * 100 if original_size > 0 else 0

    print(f"   Исходный размер: {original_size} байт")
    print(f"   Размер после сжатия: {encoded_size} байт")
    print(f"   Коэффициент сжатия: {compression_ratio:.1f}%")

    # Проверка корректности
    if input_data == decoded:
        print(f"   ✓ Декодирование успешно, данные восстановлены без потерь")
    else:
        print(f"   ✗ Ошибка декодирования!")
        print(f"     Несовпадение на позиции {next(i for i, (a, b) in enumerate(zip(input_data, decoded)) if a != b)}")

    # Пример 2: Более сложные данные
    print("\n" + "═" * 60)
    print("ПРИМЕР 2: Случайные данные с фразами")
    print("═" * 60)

    input_data2 = b"Hello, World! " * 3 + b"\x00\x00\x00\x00" + b"Python RLE " * 2 + b"\xFF\xFF\xFF"

    print("\n1) ВХОДНЫЕ ДАННЫЕ:")
    print(f"   Текстовая форма: {input_data2[:50]}...")
    print("\n   HEX-представление:")
    print(bytes_to_hex_string(input_data2, 12))

    analyze_data(input_data2)

    # Кодирование
    encoded2 = enhanced_rle_encode(input_data2)

    # Декодирование
    decoded2 = enhanced_rle_decode(encoded2)

    print("\n2) РЕЗУЛЬТАТЫ:")
    print("   Закодированные данные:")
    print(bytes_to_hex_string(encoded2, 12))

    print("\n3) СРАВНЕНИЕ РАЗМЕРОВ:")
    original_size2 = len(input_data2)
    encoded_size2 = len(encoded2)
    compression_ratio2 = (1 - encoded_size2 / original_size2) * 100 if original_size2 > 0 else 0

    print(f"   Исходный размер: {original_size2} байт")
    print(f"   Размер после сжатия: {encoded_size2} байт")
    print(f"   Коэффициент сжатия: {compression_ratio2:.1f}%")

    if input_data2 == decoded2:
        print(f"   ✓ Декодирование успешно, данные восстановлены без потерь")

    # Пример 3: Пользовательский ввод
    print("\n" + "═" * 60)
    print("ПРИМЕР 3: Пользовательские данные")
    print("═" * 60)

    user_input = input("Введите строку для сжатия (или нажмите Enter для примера): ").strip()
    if not user_input:
        user_input = "AAABBBCCCABCDABCDXYZ!!!!!     "
        print(f"   Используется пример: '{user_input}'")

    input_data3 = user_input.encode('utf-8')

    print("\n1) ВХОДНЫЕ ДАННЫЕ:")
    print(f"   Текст: '{user_input}'")
    print("\n   HEX-представление:")
    print(bytes_to_hex_string(input_data3, 12))

    analyze_data(input_data3)

    # Кодирование
    encoded3 = enhanced_rle_encode(input_data3)

    # Декодирование
    decoded3 = enhanced_rle_decode(encoded3)

    print("\n2) РЕЗУЛЬТАТЫ:")
    print("   Закодированные данные:")
    print(bytes_to_hex_string(encoded3, 12))

    print("\n3) СРАВНЕНИЕ РАЗМЕРОВ:")
    original_size3 = len(input_data3)
    encoded_size3 = len(encoded3)
    compression_ratio3 = (1 - encoded_size3 / original_size3) * 100 if original_size3 > 0 else 0

    print(f"   Исходный размер: {original_size3} байт")
    print(f"   Размер после сжатия: {encoded_size3} байт")
    print(f"   Коэффициент сжатия: {compression_ratio3:.1f}%")

    if input_data3 == decoded3:
        print(f"   ✓ Декодирование успешно, данные восстановлены без потерь")
        print(f"   Восстановленный текст: '{decoded3.decode('utf-8', errors='ignore')}'")


if __name__ == "__main__":
    main()

