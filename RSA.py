import math
import random


def is_prime(number):
    if number < 2:
        return False
    for i in range(2, int(math.sqrt(number)) + 1):
        if number % i == 0:
            return False
    return True


def generate_prime(start=100, end=1000):
    while True:
        num = random.randint(start, end)
        if is_prime(num):
            return num


def generate_keys():
    print("\nГЕНЕРАЦИЯ КЛЮЧЕЙ")

    p = generate_prime()
    q = generate_prime()
    print(f"1. Выбраны простые числа: p = {p}, q = {q}")

    n = p * q
    print(f"2. Вычислен модуль n (p * q) = {n}")

    phi = (p - 1) * (q - 1)
    print(f"3. Вычислена функция Эйлера phi = {phi}")

    e = 3
    while e < phi:
        if math.gcd(e, phi) == 1:
            break
        else:
            e += 2
    print(f"4. Выбрана открытая e = {e}")

    print(f"5. Ищем d такое, чтобы (d * {e}) % {phi} == 1")
    d = None
    for i in range(1, phi):
        if (i * e) % phi == 1:
            d = i
            break

    print(f"   Найдено d = {d}")
    print(f"   Проверка: ({d} * {e}) % {phi} = {(d * e) % phi}")

    return (e, n), (d, n)


def encrypt(message, public_key):
    e, n = public_key
    print(f"\nШИФРОВАНИЕ")
    cipher = [pow(ord(char), e, n) for char in message]
    for char, c in zip(message, cipher):
        print(f"Символ '{char}' -> {ord(char)}^{e} mod {n} = {c}")
    return cipher


def decrypt(ciphertext, private_key):
    d, n = private_key
    print(f"\n РАСШИФРОВКА")
    decrypted_chars = [chr(pow(c, d, n)) for c in ciphertext]
    for c, char in zip(ciphertext, decrypted_chars):
        print(f"Число {c} -> {c}^{d} mod {n} = {ord(char)} (символ '{char}')")
    return "".join(decrypted_chars)


if __name__ == "__main__":
    public_key, private_key = generate_keys()
    text = input("\nВведите сообщение: ")

    encrypted_msg = encrypt(text, public_key)
    print(f"\nЗАШИФРОВАНО: {encrypted_msg}")

    decrypted_msg = decrypt(encrypted_msg, private_key)
    print(f"\nРАСШИФРОВАНО: {decrypted_msg}")