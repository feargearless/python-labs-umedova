```python
# лабораторная работа 1 (номер)
# вариант 4
#1.1
def validate_ais_navigation_status(status_code):
    """
    проверяет код статуса навигации аис (0-15) и возвращает его описание.

    параметры:
    status_code (int): код статуса навигации (0-15)

    возвращает:
    str: строковое описание статуса или "неизвестный статус"
    """
    # словарь с расшифровкой кодов статуса навигации аис
    statuses = {
        0: "в плавании",
        1: "на якоре",
        2: "не на ходу",
        3: "ограниченная манёвренность",
        4: "ограниченная осадка",
        5: "пришвартован",
        6: "на буксире",
        7: "на тралении",
        8: "рыболовство",
        9: "в плавании под парусом",
        10: "резерв (10)",
        11: "резерв (11)",
        12: "резерв (12)",
        13: "резерв (13)",
        14: "ais-sart активен",
        15: "не определено"
    }
    # проверяем что код является целым числом и входит в допустимый диапазон
    if not isinstance(status_code, int) or status_code < 0 or status_code > 15:
        return "неизвестный статус"
    # возвращаем описание из словаря
    return statuses.get(status_code, "неизвестный статус")


# задание 1.2. calculate_risk_score
# =================
def calculate_risk_score(threat, vulnerability, asset):
    """
    вычисляет интегральную оценку риска по формуле:
    risk = (threat * vulnerability * asset) / 1000

    параметры:
    threat (float): оценка угрозы (например, 0-10)
    vulnerability (float): оценка уязвимости (например, 0-10)
    asset (float): ценность актива (например, 0-100)

    возвращает:
    dict: словарь с ключами "score" (float) и "level" (str)
    """
    # вычисляем числовое значение риска
    score = (threat * vulnerability * asset) / 1000

    # определяем уровень риска по пороговым значениям
    if score < 20:
        level = "низкий"
    elif score <= 50:
        level = "средний"
    else:
        level = "высокий"

    # возвращаем словарь с результатами
    return {"score": score, "level": level}


# задание 1.3. anonymize_ip
# =================
def anonymize_ip(ip, mask="XXX"):
    """
    маскирует последний октет ip-адреса, заменяя его на указанную маску.

    параметры:
    ip (str): ipv4-адрес в формате "a.b.c.d"
    mask (str): строка-маска для замены последнего октета (по умолчанию "XXX")

    возвращает:
    str: замаскированный адрес или сообщение об ошибке
    """
    # разбиваем адрес по точкам
    parts = ip.split(".")

    # проверяем что октетов ровно 4
    if len(parts) != 4:
        return "ошибка: ip-адрес должен содержать 4 октета"

    # проверяем каждый октет на корректность (число от 0 до 255)
    for part in parts:
        if not part.isdigit():
            return "ошибка: октет должен быть числом"
        if int(part) < 0 or int(part) > 255:
            return "ошибка: значение октета вне диапазона 0-255"

    # заменяем последний октет на маску
    masked = f"{parts[0]}.{parts[1]}.{parts[2]}.{mask}"
    return masked


# демонстрация работы функций
# =================
if __name__ == "__main__":
    print("=" * 50)
    print("демонстрация работы функций (вариант 4)")
    print("=" * 50)

    # тестирование функции 1
    print("\n--- задание 1.1: validate_ais_navigation_status ---")
    print(f"статус 0: {validate_ais_navigation_status(0)}")
    print(f"статус 1: {validate_ais_navigation_status(1)}")
    print(f"статус 5: {validate_ais_navigation_status(5)}")
    print(f"статус 8: {validate_ais_navigation_status(8)}")
    print(f"статус 15: {validate_ais_navigation_status(15)}")
    print(f"статус 99: {validate_ais_navigation_status(99)}")
    print(f"статус -1: {validate_ais_navigation_status(-1)}")

    # тестирование функции 2
    print("\n--- задание 1.2: calculate_risk_score ---")
    result1 = calculate_risk_score(3, 4, 50)
    print(f"риск (3, 4, 50): score={result1['score']}, level={result1['level']}")
    result2 = calculate_risk_score(5, 7, 80)
    print(f"риск (5, 7, 80): score={result2['score']}, level={result2['level']}")
    result3 = calculate_risk_score(9, 9, 100)
    print(f"риск (9, 9, 100): score={result3['score']}, level={result3['level']}")

    # тестирование функции 3
    print("\n--- задание 1.3: anonymize_ip ---")
    print(f"192.168.1.100 -> {anonymize_ip('192.168.1.100')}")
    print(f"10.0.0.5 -> {anonymize_ip('10.0.0.5')}")
    print(f"172.16.0.1 с маской '***' -> {anonymize_ip('172.16.0.1', mask='***')}")
    print(f"некорректный 999.1.1.1 -> {anonymize_ip('999.1.1.1')}")
    print(f"некорректный 1.2.3 -> {anonymize_ip('1.2.3')}")
    print(f"некорректный abc.1.1.1 -> {anonymize_ip('abc.1.1.1')}")
