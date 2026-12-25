# лабораторная работа 2
# вариант 4
# задание 1. модуль port_utils.py
# функции для проверки номеров портов и определения сервисов

def validate_port_number(port):
    """
    проверяет номер порта и возвращает его категорию.

    параметры:
    port (int или str): номер порта для проверки

    возвращает:
    str: "well-known" (0-1023), "registered" (1024-49151),
         "dynamic" (49152-65535) или "invalid" при ошибке
    """
    # пытаемся преобразовать в целое число
    try:
        port = int(port)
    except (ValueError, TypeError):
        return "invalid"

    # проверяем диапазон
    if port < 0 or port > 65535:
        return "invalid"
    if port <= 1023:
        return "well-known"
    if port <= 49151:
        return "registered"
    return "dynamic"


def get_service_name(port):
    """
    определяет название сервиса по номеру порта.

    параметры:
    port (int): номер порта

    возвращает:
    str: название сервиса или "неизвестный сервис"
    """
    # словарь известных сервисов
    services = {
        20: "ftp (data)",
        21: "ftp (control)",
        22: "ssh",
        23: "telnet",
        25: "smtp",
        53: "dns",
        80: "http",
        443: "https",
        3389: "rdp"
    }
    # проверяем что порт целое число
    try:
        port = int(port)
    except (ValueError, TypeError):
        return "неизвестный сервис"
    return services.get(port, "неизвестный сервис")


# тестирование модуля при прямом запуске
if __name__ == "__main__":
    print("=== тестирование port_utils ===")
    print(validate_port_number(80))       # well-known
    print(validate_port_number(8080))     # registered
    print(validate_port_number(50000))    # dynamic
    print(validate_port_number(-1))       # invalid
    print(validate_port_number("abc"))    # invalid
    print(get_service_name(22))           # ssh
    print(get_service_name(80))           # http
    print(get_service_name(9999))         # неизвестный сервис
