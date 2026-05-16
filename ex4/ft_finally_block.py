class PlantError(Exception):
    a: str = "Caught PlantError: Inva"
    b: str = "lid plant name to water:"

    def __init__(self, message: str = f"{a}{b}") -> None:
        self.message = message
        super().__init__(self.message)


def water_plant(plant_name: str) -> None:
    if plant_name != plant_name.capitalize():
        raise PlantError()
    print(f"Watering {plant_name}: [OK]")


def test_watering_system() -> None:
    pl: list[str] = ["Tomato", "Lettuce", "Carrots"]
    l: list[str] = ["Tomato", "lettuce'"]
    print("=== Garden Watering System ===\n")
    print("Testing valid plants...")
    print("Opening watering system")
    try:
        for i in pl:
            water_plant(i)
    except PlantError as p:
        print(f"{p} '{i}'")
        print(".. ending tests and returning to main")
        return
    finally:
        print("Closing watering system\n")
    print("Testing invalid plants...")
    try:
        for i in l:
            water_plant(i)
    except PlantError as p:
        print(f"{p} '{i}'")
        print(".. ending tests and returning to main")
        return
    finally:
        print("Closing watering system\n")


def main() -> None:
    test_watering_system()


if __name__ == "__main__":
    main()
