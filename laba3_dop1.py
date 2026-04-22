import random
import math


def is_prime(n):
    if n < 2: return False
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0: return False
    return True


def generate_prime(start=1000, end=3000):
    while True:
        p = random.randint(start, end)
        if is_prime(p): return p


def generate_keys():
    print("\nШАГ 1: ГЕНЕРАЦИЯ КЛЮЧЕЙ")
    p = generate_prime()
    g = random.randint(2, p - 1)
    # x выбирается из диапазона 1 < x < p-1
    x = random.randint(2, p - 2)
    y = pow(g, x, p)

    print(f"1. Выбрано простое число (модуль) p: {p}")
    print(f"2. Выбрано число (основание) g: {g}")
    print(f"3. Сгенерирован секретный ключ x: {x}")
    print(f"4. Вычислен публичный ключ y (g^x mod p): {y}")
    return (p, g, y), x


def encrypt(message, public_key):
    p, g, y = public_key
    cipher_text = []
    print("\nШАГ 2: ШИФРОВАНИЕ")

    for char in message:
        m = ord(char)
        # k должен быть взаимно прост с (p-1), берем случайное
        k = random.randint(2, p - 2)

        # a = g^k mod p
        a = pow(g, k, p)
        # b = (y^k * m) mod p
        y_k = pow(y, k, p)
        b = (y_k * m) % p

        print(f"Символ '{char}' (m={m}):")
        print(f"  - Выбран случайный сессионный ключ k: {k}")
        print(f"  - Вычислено a (g^k mod p): {a}")
        print(f"  - Вычислено b (y^k * m mod p): {b}")
        cipher_text.append((a, b))

    return cipher_text


def decrypt(cipher_text, private_key, p):
    x = private_key
    decrypted_message = ""
    print("\nШАГ 3: РАСШИФРОВКА")

    for a, b in cipher_text:
        # m = b * (a^x)^(-1) mod p => по теореме Ферма: b * a^(p-1-x) mod p
        exponent = p - 1 - x
        m = (b * pow(a, exponent, p)) % p
        char = chr(m)

        print(f"Пара ({a}, {b}):")
        print(f"  - Вычислено m (b * a^(p-1-x) mod p): {m} => символ '{char}'")
        decrypted_message += char

    return decrypted_message


if __name__ == "__main__":
    pub_key, priv_key = generate_keys()
    p_val = pub_key[0]

    user_text = input("\nВведите сообщение: ")
    encrypted_data = encrypt(user_text, pub_key)

    print(f"\nИтоговый шифротекст: {encrypted_data}")

    decrypted_data = decrypt(encrypted_data, priv_key, p_val)
    print(f"\nРезультат: {decrypted_data}")