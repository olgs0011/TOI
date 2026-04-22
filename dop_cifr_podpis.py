import math
import random
import hashlib


# БАЗОВЫЕ ФУНКЦИИ RSA

def is_prime(number):
    if number < 2:
        return False
    for i in range(2, int(math.sqrt(number)) + 1):
        if number % i == 0:
            return False
    return True


def generate_prime(start=1000, end=5000):
    while True:
        num = random.randint(start, end)
        if is_prime(num):
            return num


def generate_keys():
    print("ШАГ 1: ГЕНЕРАЦИЯ КЛЮЧЕЙ")
    p = generate_prime()
    q = generate_prime()
    n = p * q
    phi = (p - 1) * (q - 1)

    e = 65537  # Стандартное значение e
    if math.gcd(e, phi) != 1:  # Если не подходит, ищем перебором
        e = 3
        while math.gcd(e, phi) != 1:
            e += 2

    # Ищем d (обратное число по модулю)
    d = pow(e, -1, phi)

    print(f"Публичный ключ (e, n): ({e}, {n})")
    print(f"Приватный ключ (d, n): ({d}, {n})")
    return (e, n), (d, n)


# ЛОГИКА ЦИФРОВОЙ ПОДПИСИ

def get_hash_as_int(message, n):
    """Превращаем SHA-256 хеш сообщения в число, которое меньше n"""
    hash_hex = hashlib.sha384(message.encode('utf-8')).hexdigest()
    hash_int = int(hash_hex, 16)
    # Хеш должен быть меньше n для корректной работы RSA
    return hash_int % n


def sign_message(message, private_key):
    d, n = private_key
    print(f"\nШАГ 2: СОЗДАНИЕ ПОДПИСИ")

    # 1. Хешируем
    h = get_hash_as_int(message, n)
    print(f"1. Числовое значение хеша (h): {h}")

    # 2. Подписываем: S = h^d mod n
    signature = pow(h, d, n)
    print(f"2. Вычисленная подпись (S = h^d mod n): {signature}")
    return signature


def verify_signature(message, signature, public_key):
    e, n = public_key
    print(f"\nШАГ 3: ПРОВЕРКА ПОДПИСИ ДЛЯ: '{message}'")

    # 1. Получаем хеш сообщения, которое пришло
    h_original = get_hash_as_int(message, n)

    # 2. Восстанавливаем хеш из подписи: h' = S^e mod n
    h_recovered = pow(signature, e, n)

    print(f"1. Ожидаемый хеш: {h_original}")
    print(f"2. Восстановленный из подписи: {h_recovered}")

    if h_original == h_recovered:
        print("[РЕЗУЛЬТАТ] Подпись ВЕРНА. Авторство подтверждено.")
        return True
    else:
        print("[РЕЗУЛЬТАТ] Подпись НЕВЕРНА! Данные были изменены.")
        return False


# --- ТЕСТИРОВАНИЕ ---

if __name__ == "__main__":
    # 1. Генерируем ключи
    pub_key, priv_key = generate_keys()

    # 2. Отправитель подписывает документ
    document = "Сдать лабу в понедельник"
    sig = sign_message(document, priv_key)

    # 3. Получатель проверяет оригинал
    verify_signature(document, sig, pub_key)

    # 4. Попытка подделки
    fake_document = "Сдать лабу во ВТОРНИК"
    verify_signature(fake_document, sig, pub_key)