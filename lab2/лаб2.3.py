# лабораторная работа 2
# вариант 4
# задание 3. 

from modules import port_utils
from modules import traffic_utils


def main():
    """основная функция программы."""
    print("=" * 50)
    print("мониторинг сетевых параметров (вариант 4)")
    print("=" * 50)

    # запрос номера порта
    port_input = input("\nвведите номер порта: ")
    category = port_utils.validate_port_number(port_input)
    service = port_utils.get_service_name(port_input)
    print(f"категория порта: {category}")
    print(f"сервис: {service}")

    # запрос параметров трафика
    traffic_input = input("\nвведите объём трафика (мб): ")
    time_input = input("введите время передачи (сек): ")
    speed = traffic_utils.calculate_bandwidth(traffic_input, time_input)
    if speed is None:
        print("ошибка: некорректные данные о трафике или времени")
    else:
        load = traffic_utils.classify_load(speed)
        print(f"средняя скорость: {speed:.2f} мбит/с")
        print(f"нагрузка: {load}")

    print("=" * 50)


if __name__ == "__main__":
    main()
