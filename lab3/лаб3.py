# лабораторная работа 3
# вариант 4

import os
import random
from datetime import datetime, timedelta

# задание 1

def calculate_availability(uptime_log):
    """
    вычисляет коэффициент доступности системы за последние 30 дней.

    параметры:
    uptime_log (list): список временных меток работы системы
                       (строки в формате "YYYY-MM-DD HH:MM:SS"
                       или объекты datetime)

    возвращает:
    dict: словарь с ключами:
          "availability" (float) — процент доступности,
          "uptime_days" (float) — суммарное время работы в днях,
          "period_days" (int) — длительность периода (30),
          "message" (str) — человекочитаемый результат
    """
    # проверяем что передан список
    if not isinstance(uptime_log, list) or not uptime_log:
        return {
            "availability": 0.0,
            "uptime_days": 0.0,
            "period_days": 30,
            "message": "ошибка: пустой или некорректный список временных меток"
        }

    # преобразуем строки в datetime
    timestamps = []
    for item in uptime_log:
        try:
            if isinstance(item, datetime):
                timestamps.append(item)
            else:
                # пробуем стандартный формат
                timestamps.append(datetime.strptime(item, "%Y-%m-%d %H:%M:%S"))
        except (ValueError, TypeError):
            # пропускаем некорректные записи
            continue

    if len(timestamps) < 2:
        return {
            "availability": 0.0,
            "uptime_days": 0.0,
            "period_days": 30,
            "message": "ошибка: недостаточно корректных временных меток"
        }

    # сортируем по времени
    timestamps.sort()

    # считаем суммарное время работы как сумму интервалов между последовательными метками
    uptime_seconds = 0
    for i in range(1, len(timestamps)):
        delta = timestamps[i] - timestamps[i - 1]
        uptime_seconds += delta.total_seconds()

    # переводим в дни
    uptime_days = uptime_seconds / 86400
    period_days = 30

    # коэффициент доступности: сколько процентов от 30 дней система работала
    availability = (uptime_days / period_days) * 100
    # ограничиваем максимумом 100%
    if availability > 100:
        availability = 100.0

    # формируем сообщение
    if availability >= 99.9:
        message = "доступность в норме (≥ 99.9%)"
    else:
        message = "требуется проверка (< 99.9%)"

    return {
        "availability": round(availability, 2),
        "uptime_days": round(uptime_days, 2),
        "period_days": period_days,
        "message": message
    }


# задание 2. 

def count_log_files(directory, date):
    """
    подсчитывает количество файлов логов в каталоге,
    созданных в указанный день.

    параметры:
    directory (str): путь к каталогу
    date (str): дата в формате "YYYY-MM-DD"

    возвращает:
    int: количество файлов логов, созданных в указанный день
         (0 при ошибке или отсутствии файлов)
    """
    # проверяем существование каталога
    if not os.path.isdir(directory):
        return 0

    # парсим дату
    try:
        target_date = datetime.strptime(date, "%Y-%m-%d").date()
    except (ValueError, TypeError):
        return 0

    count = 0

    # обходим каталог рекурсивно
    for root, dirs, files in os.walk(directory):
        for filename in files:
            # проверяем что файл — лог (расширение .log или имя содержит log)
            if not (filename.endswith(".log") or "log" in filename.lower()):
                continue

            filepath = os.path.join(root, filename)

            try:
                # время создания файла (на windows — creation time,
                # на linux — ctime, используем getmtime как универсальный вариант)
                mtime = os.path.getmtime(filepath)
                file_date = datetime.fromtimestamp(mtime).date()

                if file_date == target_date:
                    count += 1
            except OSError:
                # пропускаем файлы, к которым нет доступа
                continue

    return count



# задание 3.


def generate_random_ip():
    """
    генерирует случайный ipv4-адрес, не попадающий
    в зарезервированные диапазоны (127.x.x.x, 0.x.x.x).

    возвращает:
    str: случайный ipv4-адрес в формате "a.b.c.d"
    """
    # зарезервированные первые октеты
    reserved_first_octets = {0, 127}

    # генерируем до тех пор, пока адрес не будет корректным
    while True:
        octets = [random.randint(0, 255) for _ in range(4)]
        # проверяем что первый октет не зарезервирован
        if octets[0] in reserved_first_octets:
            continue
        # возвращаем адрес в виде строки
        return ".".join(str(o) for o in octets)


# ============================================================
# демонстрация работы функций
# ============================================================

if __name__ == "__main__":
    print("=" * 60)
    print("демонстрация работы функций (вариант 4)")
    print("=" * 60)

    # ----- задание 1 -----
    print("\n--- задание 1: calculate_availability ---")

    # сформируем тестовый лог: система работала с перерывами
    # в течение 10 дней (пример)
    now = datetime.now()
    test_log = [
        (now - timedelta(days=10)).strftime("%Y-%m-%d %H:%M:%S"),
        (now - timedelta(days=5)).strftime("%Y-%m-%d %H:%M:%S"),
        (now - timedelta(days=1)).strftime("%Y-%m-%d %H:%M:%S"),
        now.strftime("%Y-%m-%d %H:%M:%S"),
    ]

    result = calculate_availability(test_log)
    print(f"доступность: {result['availability']}%")
    print(f"время работы: {result['uptime_days']} дн. из {result['period_days']}")
    print(f"статус: {result['message']}")

    # пустой список — обработка ошибки
    print(f"\nпустой список: {calculate_availability([])['message']}")

    # ----- задание 2 -----
    print("\n--- задание 2: count_log_files ---")
    today_str = datetime.now().strftime("%Y-%m-%d")

    # создадим временный каталог с тестовыми логами
    test_dir = "test_logs"
    if not os.path.exists(test_dir):
        os.makedirs(test_dir)
    # создадим два лог-файла
    for i in range(2):
        with open(os.path.join(test_dir, f"app_{i}.log"), "w", encoding="utf-8") as f:
            f.write(f"тестовая запись {i}\n")

    count_today = count_log_files(test_dir, today_str)
    count_old = count_log_files(test_dir, "2020-01-01")
    print(f"файлов логов за сегодня ({today_str}): {count_today}")
    print(f"файлов логов за 2020-01-01: {count_old}")
    print(f"несуществующий каталог: {count_log_files('no_such_dir', today_str)}")

    # ----- задание 3 -----
    print("\n--- задание 3: generate_random_ip ---")
    for _ in range(10):
        print(f"случайный ip: {generate_random_ip()}")

    print("\n" + "=" * 60)
