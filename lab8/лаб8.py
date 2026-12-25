# лабораторная работа 8
# вариант 4

import hashlib
import os
import socket
from datetime import datetime


#задание 1

def get_file_metadata_with_hash(filepath):
    """
    возвращает словарь с информацией о файле:
    имя, размер (в байтах), дата изменения и хеш (sha-256).

    параметры:
    filepath (str): путь к файлу

    возвращает:
    dict: словарь с ключами "name", "size", "modified", "sha256"
          или None при ошибке
    """
    try:
        # проверяем что файл существует
        if not os.path.isfile(filepath):
            print(f"ошибка: файл {filepath} не найден")
            return None

        # получаем имя (только имя файла, без пути)
        name = os.path.basename(filepath)

        # размер в байтах
        size = os.path.getsize(filepath)

        # дата последнего изменения
        mtime = os.path.getmtime(filepath)
        modified = datetime.fromtimestamp(mtime).strftime("%Y-%m-%d %H:%M:%S")

        # вычисляем sha-256 блоками по 4096 байт
        hasher = hashlib.new("sha256")
        with open(filepath, "rb") as f:
            for block in iter(lambda: f.read(4096), b""):
                hasher.update(block)
        file_hash = hasher.hexdigest()

        # формируем результат
        return {
            "name": name,
            "size": size,
            "modified": modified,
            "sha256": file_hash
        }
    except FileNotFoundError:
        print(f"ошибка: файл {filepath} не найден")
        return None
    except PermissionError:
        print(f"ошибка: нет прав на чтение {filepath}")
        return None
    except OSError as e:
        print(f"ошибка при работе с файлом: {e}")
        return None



#задание 2

def check_database_port(host, timeout=1):
    """
    проверяет, открыт ли стандартный порт mysql (3306) на хосте.
    возвращает строку с предупреждением, если порт открыт.

    параметры:
    host (str): адрес хоста (ip или доменное имя)
    timeout (float): таймаут соединения в секундах (по умолчанию 1)

    возвращает:
    str: сообщение о результате проверки
    """
    port = 3306
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(timeout)
    try:
        result = sock.connect_ex((host, port))
        if result == 0:
            # порт открыт — предупреждение
            return (f"ВНИМАНИЕ: порт mysql ({port}) на {host} открыт. "
                    f"это может быть уязвимостью — база данных не должна "
                    f"быть доступна из внешней сети.")
        else:
            # порт закрыт — это хорошо
            return f"порт mysql ({port}) на {host} закрыт (безопасно)."
    except socket.gaierror:
        return f"ошибка: не удалось разрешить хост {host}"
    except socket.timeout:
        return f"ошибка: таймаут подключения к {host}:{port}"
    except Exception as e:
        return f"сетевая ошибка: {e}"
    finally:
        # обязательно закрываем сокет
        sock.close()



#задание 3

def compare_hashes(hash1, hash2):
    """
    сравнивает две хеш-строки без учёта регистра.

    параметры:
    hash1 (str): первая хеш-строка
    hash2 (str): вторая хеш-строка

    возвращает:
    bool: True если хеши идентичны (без учёта регистра), иначе False
    """
    # проверяем что оба аргумента строки
    if not isinstance(hash1, str) or not isinstance(hash2, str):
        return False
    # сравниваем в нижнем регистре
    return hash1.lower() == hash2.lower()



# демонстрация работы функций


if __name__ == "__main__":
    print("=" * 60)
    print("лабораторная работа 8. демонстрация (вариант 4)")
    print("=" * 60)

    # ----- задание 1 -----
    print("\n--- задание 1: get_file_metadata_with_hash ---")

    # создаём тестовый файл
    test_file = "test_config.txt"
    with open(test_file, "w", encoding="utf-8") as f:
        f.write("system=secure\nencryption=aes-256\nport=443\n")

    info = get_file_metadata_with_hash(test_file)
    if info:
        print(f"имя: {info['name']}")
        print(f"размер: {info['size']} байт")
        print(f"изменён: {info['modified']}")
        print(f"sha-256: {info['sha256']}")

    # несуществующий файл — обработка ошибки
    print("\nнесуществующий файл:")
    get_file_metadata_with_hash("no_such_file.txt")

    # ----- задание 2 -----
    print("\n--- задание 2: check_database_port ---")
    print(check_database_port("127.0.0.1"))
    print(check_database_port("nonexistent.invalid.host"))

    # ----- задание 3 -----
    print("\n--- задание 3: compare_hashes ---")

    h1 = "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
    h2 = "E3B0C44298FC1C149AFBF4C8996FB92427AE41E4649B934CA495991B7852B855"
    h3 = "0000000000000000000000000000000000000000000000000000000000000000"

    print(f"одинаковые (разный регистр): {compare_hashes(h1, h2)}")
    print(f"разные: {compare_hashes(h1, h3)}")
    print(f"не строка: {compare_hashes(h1, 123)}")

    print("\n" + "=" * 60)
