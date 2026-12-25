# лабораторная работа 7
# вариант 4

import json
import os



# задание 1. класс Cargo и дочерний HazardousCargo

class Cargo:
    """
    базовый класс, представляющий груз на судне.
    """

    def __init__(self, cargo_type):
        """
        инициализация груза.

        параметры:
        cargo_type (str): тип груза
        """
        self.cargo_type = cargo_type

    def is_dangerous(self):
        """
        проверяет, является ли груз опасным.
        в базовом классе любой груз считается безопасным.

        возвращает:
        bool: False (по умолчанию)
        """
        return False

    def __str__(self):
        """строковое представление груза."""
        return f"груз '{self.cargo_type}'"


class HazardousCargo(Cargo):
    """
    дочерний класс для опасных грузов.
    переопределяет метод is_dangerous().
    """

    def __init__(self, cargo_type):
        """
        инициализация опасного груза.

        параметры:
        cargo_type (str): тип груза
        """
        # вызываем конструктор родителя
        super().__init__(cargo_type)

    def is_dangerous(self):
        """
        проверяет, является ли груз опасным.
        опасными считаются: нефть, газ, химикаты.

        возвращает:
        bool: True если тип груза входит в список опасных, иначе False
        """
        # список опасных типов груза (в нижнем регистре)
        hazardous_types = {"нефть", "газ", "химикаты"}
        return self.cargo_type.lower() in hazardous_types



# задание 2. класс Route и дочерний RiskRoute

class Route:
    """
    базовый класс, представляющий морской маршрут.
    """

    def __init__(self, start_port, end_port):
        """
        инициализация маршрута.

        параметры:
        start_port (str): порт отправления
        end_port (str): порт назначения
        """
        self.start_port = start_port
        self.end_port = end_port

    def calculate_risk(self):
        """
        рассчитывает уровень риска маршрута.
        в базовом классе риск всегда низкий.

        возвращает:
        str: "низкий"
        """
        return "низкий"

    def __str__(self):
        """строковое представление маршрута."""
        return f"маршрут {self.start_port} -> {self.end_port}"


class RiskRoute(Route):
    """
    дочерний класс маршрута с учётом погодных условий.
    переопределяет метод calculate_risk().
    """

    def __init__(self, start_port, end_port, weather_score):
        """
        инициализация маршрута с погодным баллом.

        параметры:
        start_port (str): порт отправления
        end_port (str): порт назначения
        weather_score (int): погодный балл (0-100)
        """
        # вызываем конструктор родителя
        super().__init__(start_port, end_port)
        self.weather_score = weather_score

    def calculate_risk(self):
        """
        рассчитывает уровень риска с учётом погодного балла.
        чем хуже погода — тем выше риск.

        возвращает:
        str: "высокий", "средний" или "низкий"
        """
        # если погодный балл высокий — риск высокий
        if self.weather_score >= 70:
            return "высокий"
        # если средний — риск средний
        if self.weather_score >= 40:
            return "средний"
        # иначе — низкий
        return "низкий"

    def __str__(self):
        """строковое представление маршрута с погодой."""
        return (f"маршрут {self.start_port} -> {self.end_port} "
                f"(погодный балл: {self.weather_score})")



# задание 3. работа с json

def export_route_to_json(route_obj, filename):
    """
    преобразует объект маршрута в словарь и сохраняет в json-файл.

    параметры:
    route_obj (Route): объект маршрута (может быть RiskRoute)
    filename (str): путь к json-файлу

    возвращает:
    bool: True при успешном сохранении, False при ошибке
    """
    # формируем словарь из атрибутов объекта
    route_dict = {
        "type": route_obj.__class__.__name__,
        "start_port": route_obj.start_port,
        "end_port": route_obj.end_port,
        "risk": route_obj.calculate_risk()
    }
    # если это RiskRoute — добавляем weather_score
    if isinstance(route_obj, RiskRoute):
        route_dict["weather_score"] = route_obj.weather_score

    # сохраняем в файл
    try:
        # создаём папку data, если её нет
        directory = os.path.dirname(filename)
        if directory and not os.path.exists(directory):
            os.makedirs(directory)
        with open(filename, "w", encoding="utf-8") as file:
            json.dump(route_dict, file, indent=4, ensure_ascii=False)
        print(f"маршрут сохранён в {filename}")
        return True
    except Exception as e:
        print(f"ошибка сохранения: {e}")
        return False


def import_route_from_json(filename):
    """
    загружает json-файл и создаёт на его основе объект маршрута.

    параметры:
    filename (str): путь к json-файлу

    возвращает:
    Route или RiskRoute: объект маршрута или None при ошибке
    """
    # читаем файл
    try:
        with open(filename, "r", encoding="utf-8") as file:
            data = json.load(file)
    except FileNotFoundError:
        print(f"файл {filename} не найден")
        return None
    except json.JSONDecodeError:
        print(f"ошибка: файл {filename} содержит некорректный json")
        return None

    # создаём объект в зависимости от типа
    route_type = data.get("type")
    start_port = data.get("start_port")
    end_port = data.get("end_port")

    if route_type == "RiskRoute" and "weather_score" in data:
        return RiskRoute(start_port, end_port, data["weather_score"])
    return Route(start_port, end_port)



# демонстрация работы классов и функций

if __name__ == "__main__":
    print("=" * 60)
    print("лабораторная работа 7. демонстрация (вариант 4)")
    print("=" * 60)

    # ----- задание 1: классы Cargo и HazardousCargo -----
    print("\n--- задание 1: классы Cargo и HazardousCargo ---")

    cargo_regular = Cargo("контейнеры")
    cargo_oil = HazardousCargo("нефть")
    cargo_gas = HazardousCargo("газ")
    cargo_chem = HazardousCargo("химикаты")
    cargo_grain = HazardousCargo("зерно")

    print(f"{cargo_regular} — опасный? {cargo_regular.is_dangerous()}")
    print(f"{cargo_oil} — опасный? {cargo_oil.is_dangerous()}")
    print(f"{cargo_gas} — опасный? {cargo_gas.is_dangerous()}")
    print(f"{cargo_chem} — опасный? {cargo_chem.is_dangerous()}")
    print(f"{cargo_grain} — опасный? {cargo_grain.is_dangerous()}")

    # ----- задание 2: классы Route и RiskRoute -----
    print("\n--- задание 2: классы Route и RiskRoute ---")

    simple_route = Route("СПБ", "Хельсинки")
    print(f"{simple_route} — риск: {simple_route.calculate_risk()}")

    good_weather = RiskRoute("СПБ", "Калининград", 20)
    mid_weather = RiskRoute("СПБ", "Калининград", 50)
    bad_weather = RiskRoute("СПБ", "Калининград", 85)

    print(f"{good_weather} — риск: {good_weather.calculate_risk()}")
    print(f"{mid_weather} — риск: {mid_weather.calculate_risk()}")
    print(f"{bad_weather} — риск: {bad_weather.calculate_risk()}")

    # демонстрация полиморфизма: все объекты в одном списке
    print("\nполиморфизм (общий метод calculate_risk):")
    routes = [simple_route, good_weather, mid_weather, bad_weather]
    for r in routes:
        print(f"  {r} -> {r.calculate_risk()}")

    # ----- задание 3: работа с json -----
    print("\n--- задание 3: работа с json ---")

    # сохраняем простой маршрут
    export_route_to_json(simple_route, "data/route_simple.json")
    # сохраняем risk-маршрут
    export_route_to_json(bad_weather, "data/route_risk.json")

    # загружаем обратно
    print("\nзагрузка из route_simple.json:")
    loaded1 = import_route_from_json("data/route_simple.json")
    if loaded1:
        print(f"  {loaded1} — риск: {loaded1.calculate_risk()}")

    print("\nзагрузка из route_risk.json:")
    loaded2 = import_route_from_json("data/route_risk.json")
    if loaded2:
        print(f"  {loaded2} — риск: {loaded2.calculate_risk()}")
        print(f"  weather_score: {loaded2.weather_score}")

    # обработка ошибки: несуществующий файл
    print("\nзагрузка из несуществующего файла:")
    import_route_from_json("data/no_such_file.json")

    print("\n" + "=" * 60)
