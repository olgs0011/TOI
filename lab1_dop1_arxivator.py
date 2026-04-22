import os
import struct


class LZ77Archiver:
    def __init__(self, window_size=1024):
        self.window_size = window_size

    def get_monotone_code(self, l):
        if l <= 0: return ""
        bin_l = bin(l)[2:]
        return '1' * (len(bin_l) - 1) + '0' + bin_l[1:]

    def decode_monotone(self, bit_stream, start_idx):
        m = 0
        while bit_stream[start_idx + m] == '1':
            m += 1
        val_bin = '1' + bit_stream[start_idx + m + 1: start_idx + 2 * m + 1]
        return int(val_bin, 2), start_idx + 2 * m + 1

    def compress_file(self, input_path):
        output_path = input_path + ".lz77"
        with open(input_path, 'rb') as f:
            data = f.read()

        n = len(data)
        current_pos = 0
        bit_stream = ""

        print(f" НАЧАЛО СЖАТИЯ (Файл: {input_path}, Размер: {n} байт)")

        while current_pos < n:
            best_d_val, max_l = -1, 0
            limit = min(current_pos, self.window_size)

            # Поиск совпадений
            for d in range(1, limit + 1):
                l = 0
                while (current_pos + l < n and
                       data[current_pos - d + l] == data[current_pos + l]):
                    l += 1
                    if current_pos - d + l >= current_pos: break
                if l > max_l:
                    max_l, best_d_val = l, d

            # Вывод лога
            if max_l > 1:
                # Нашли повтор
                match_str = data[current_pos:current_pos + max_l].decode('utf-8', errors='replace')
                print(f"[{current_pos:04d}] ССЫЛКА: Назад на {best_d_val}, Длина {max_l} | Текст: '{match_str}'")

                d_bit_len = (current_pos - 1).bit_length() if current_pos > 1 else 1
                bit_stream += "1" + bin(best_d_val - 1)[2:].zfill(d_bit_len) + self.get_monotone_code(max_l)
                current_pos += max_l
            else:
                # Теперь выводим HEX-код байта, чтобы не было "ромбиков"
                byte_val = data[current_pos]
                print(f"[{current_pos:04d}] ЛИТЕРАЛ: {hex(data[current_pos])} (часть символа)")

                bit_stream += "0" + bin(data[current_pos])[2:].zfill(8)
                current_pos += 1

        # Формирование байтов
        byte_array = bytearray()
        for i in range(0, len(bit_stream), 8):
            byte_array.append(int(bit_stream[i:i + 8].ljust(8, '0'), 2))

        with open(output_path, 'wb') as f:
            f.write(struct.pack('I', n))
            f.write(byte_array)

        compressed_size = len(byte_array) + 4
        print(f"СЖАТИЕ ЗАВЕРШЕНО")
        print(
            f"Оригинал: {n} байт | Сжатый: {compressed_size} байт | Эффективность: {100 - (compressed_size / n * 100):.2f}%\n")

    def decompress_file(self, archive_path):
        output_path = archive_path.replace(".lz77", "_restored")
        print(f"НАЧАЛО РАСПАКОВКИ (Архив: {archive_path})")

        with open(archive_path, 'rb') as f:
            original_size = struct.unpack('I', f.read(4))[0]
            compressed_data = f.read()

        bit_stream = "".join(bin(b)[2:].zfill(8) for b in compressed_data)
        decoded_data = bytearray()
        bit_idx = 0

        while len(decoded_data) < original_size:
            flag = bit_stream[bit_idx]
            bit_idx += 1

            if flag == '0':
                byte_val = int(bit_stream[bit_idx: bit_idx + 8], 2)
                decoded_data.append(byte_val)
                bit_idx += 8
                print(f"Восстановлен литерал: {hex(byte_val)}")
            else:
                current_pos = len(decoded_data)
                d_bit_len = (current_pos - 1).bit_length() if current_pos > 1 else 1
                d_val = int(bit_stream[bit_idx: bit_idx + d_bit_len], 2) + 1
                bit_idx += d_bit_len
                l_val, bit_idx = self.decode_monotone(bit_stream, bit_idx)

                match_fragment = bytearray()
                for i in range(l_val):
                    b = decoded_data[current_pos - d_val + i]
                    decoded_data.append(b)
                    match_fragment.append(b)

                print(
                    f"Восстановлена ссылка: Назад на {d_val}, длина {l_val} -> '{match_fragment.decode('utf-8', errors='replace')}'")

        with open(output_path, 'wb') as f:
            f.write(decoded_data)
        print(f"РАСПАКОВКА ЗАВЕРШЕНА: {output_path}\n")


if __name__ == "__main__":
    # Создаём тестовый файл
    test_text = "абракадабра абракадабра"
    with open("my_text.txt", "w", encoding="utf-8") as f:
        f.write(test_text)

    arch = LZ77Archiver(window_size=1024)
    arch.compress_file("my_text.txt")
    arch.decompress_file("my_text.txt.lz77")