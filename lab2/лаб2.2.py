# лабораторная работа 2
# вариант 4
# задание 2. модуль traffic_utils.py
# функции для расчёта пропускной способности и классификации нагрузки

def calculate_bandwidth(traffic_mb, time_seconds):
    """
    вычисляет среднюю пропускную способность канала.

    параметры:
    traffic_mb (float): объём переданных данных в мегабайтах
    time_seconds (float): время передачи в секундах

    возвращает:
    float: средняя скорость в мбит/с или None при некорректных данных
    """
    # проверяем корректность входных данных
    try:
        traffic_mb = float(traffic_mb)
        time_seconds = float(time_seconds)
    except (ValueError, TypeError):
        return None
    if traffic_mb < 0 or time_seconds <= 0:
        return None
    # 1 мбайт = 8 мбит
    speed_mbps = (traffic_mb * 8) / time_seconds
    return speed_mbps


def classify_load(speed_mbps):
    """
    классифицирует нагрузку по скорости.

    параметры:
    speed_mbps (float): скорость в мбит/с

    возвращает:
    str: "норма", "высокая нагрузка" или "критическая нагрузка"
    """
    if speed_mbps is None:
        return "некорректные данные"
    if speed_mbps < 100:
        return "норма"
    if speed_mbps <= 500:
        return "высокая нагрузка"
    return "критическая нагрузка"


def convert_units(value, from_unit, to_unit):
    """
    конвертирует значение между единицами кб, мб, гб.

    параметры:
    value (float): числовое значение
    from_unit (str): исходная единица ("кб", "мб", "гб")
    to_unit (str): целевая единица ("кб", "мб", "гб")

    возвращает:
    float: преобразованное значение или None при ошибке
    """
    # коэффициенты перевода в байты (условно 1 кб = 1024 байт)
    units = {
        "кб": 1024,
        "мб": 1024 ** 2,
        "гб": 1024 ** 3
    }
    # приводим единицы к нижнему регистру
    from_unit = from_unit.lower()
    to_unit = to_unit.lower()
    if from_unit not in units or to_unit not in units:
        return None
    try:
        value = float(value)
    except (ValueError, TypeError):
        return None
    # переводим в байты, затем в целевую единицу
    bytes_value = value * units[from_unit]
    return bytes_value / units[to_unit]


# тестирование модуля при прямом запуске
if __name__ == "__main__":
    print("=== тестирование traffic_utils ===")
    speed = calculate_bandwidth(100, 10)
    print(f"скорость: {speed:.2f} мбит/с")
    print(classify_load(50))              # норма
    print(classify_load(200))             # высокая нагрузка
    print(classify_load(600))             # критическая нагрузка
    print(convert_units(1, "гб", "мб"))   # 1024.0
    print(convert_units(512, "мб", "гб")) # 0.5
