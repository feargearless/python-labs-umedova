# лабораторная работа 6
# вариант 4

class Cargo:
    """
    класс, представляющий груз на судне.
    хранит тип груза и его вес.
    """

    def __init__(self, cargo_type, weight):
        """
        инициализация груза.

        параметры:
        cargo_type (str): тип груза (например, "нефть", "газ", "контейнеры")
        weight (float): вес груза в тоннах
        """
        self.cargo_type = cargo_type
        self.weight = weight

    def is_hazardous(self):
        """
        проверяет, является ли груз опасным.

        возвращает:
        bool: True, если тип груза — "нефть", "газ" или "химикаты",
              иначе False
        """
        # список опасных типов груза (в нижнем регистре для сравнения)
        hazardous_types = {"нефть", "газ", "химикаты"}
        # сравниваем без учёта регистра
        return self.cargo_type.lower() in hazardous_types

    def __str__(self):
        """строковое представление груза."""
        return f"груз '{self.cargo_type}' ({self.weight} т)"


class Route:
    """
    класс, представляющий морской маршрут между двумя портами.
    """

    def __init__(self, start_port, end_port, distance):
        """
        инициализация маршрута.

        параметры:
        start_port (str): порт отправления
        end_port (str): порт назначения
        distance (float): расстояние в морских милях
        """
        self.start_port = start_port
        self.end_port = end_port
        self.distance = distance

    def calculate_risk(self):
        """
        рассчитывает уровень риска маршрута на основе расстояния.

        возвращает:
        str: "высокий" (> 5000 миль),
             "средний" (2000-5000 миль),
             "низкий" (< 2000 миль)
        """
        # чем больше расстояние — тем выше риск
        if self.distance > 5000:
            return "высокий"
        if self.distance >= 2000:
            return "средний"
        return "низкий"

    def __str__(self):
        """строковое представление маршрута."""
        return f"маршрут {self.start_port} -> {self.end_port} ({self.distance} миль)"


class ShipManager:
    """
    класс-менеджер для хранения списка судов.
    позволяет добавлять суда и получать список их имён.
    """

    def __init__(self):
        """
        инициализация менеджера судов.
        создаёт пустой список судов.
        """
        self.ships = []

    def add_ship(self, name):
        """
        добавляет судно в список.

        параметры:
        name (str): название судна

        возвращает:
        bool: True если судно добавлено, False если название пустое
        """
        # проверяем что название не пустое
        if not name or not isinstance(name, str):
            return False
        # добавляем судно в список
        self.ships.append({"name": name})
        return True

    def get_all_ships(self):
        """
        возвращает список имён всех судов.

        возвращает:
        list: список строк с названиями судов
        """
        # извлекаем имена из списка словарей
        return [ship["name"] for ship in self.ships]

    def count_ships(self):
        """
        возвращает количество судов в менеджере.

        возвращает:
        int: количество судов
        """
        return len(self.ships)



# демонстрация работы классов

if __name__ == "__main__":
    print("=" * 60)
    print("лабораторная работа 6. демонстрация (вариант 4)")
    print("=" * 60)

    # ----- задание 1: класс Cargo -----
    print("\n--- задание 1: класс Cargo ---")

    cargo1 = Cargo("нефть", 1500)
    cargo2 = Cargo("контейнеры", 800)
    cargo3 = Cargo("газ", 2000)
    cargo4 = Cargo("химикаты", 300)
    cargo5 = Cargo("зерно", 1000)

    print(f"{cargo1} — опасный? {cargo1.is_hazardous()}")
    print(f"{cargo2} — опасный? {cargo2.is_hazardous()}")
    print(f"{cargo3} — опасный? {cargo3.is_hazardous()}")
    print(f"{cargo4} — опасный? {cargo4.is_hazardous()}")
    print(f"{cargo5} — опасный? {cargo5.is_hazardous()}")

    # ----- задание 2: класс Route -----
    print("\n--- задание 2: класс Route ---")

    route1 = Route("СПБ", "Владивосток", 8000)
    route2 = Route("СПБ", "Калининград", 2500)
    route3 = Route("СПБ", "Хельсинки", 500)
    route4 = Route("СПБ", "Новороссийск", 5000)

    print(f"{route1} — риск: {route1.calculate_risk()}")
    print(f"{route2} — риск: {route2.calculate_risk()}")
    print(f"{route3} — риск: {route3.calculate_risk()}")
    print(f"{route4} — риск: {route4.calculate_risk()}")

    # ----- задание 3: класс ShipManager -----
    print("\n--- задание 3: класс ShipManager ---")

    manager = ShipManager()

    # добавляем суда
    manager.add_ship("Titanic")
    manager.add_ship("Aurora")
    manager.add_ship("Varyag")
    # пробуем добавить пустое название — должно вернуть False
    print(f"добавление пустого названия: {manager.add_ship('')}")

    print(f"количество судов: {manager.count_ships()}")
    print(f"список судов: {manager.get_all_ships()}")

    print("\n" + "=" * 60)
