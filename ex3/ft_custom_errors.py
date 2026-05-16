class GardenError(Exception):
    def __init__(self, message: str = "Unknown garden error") -> None:
        super().__init__(message)


class PlantError(GardenError):
    def __init__(self, message: str = "Unknown plant error") -> None:
        super().__init__(message)


class WaterError(GardenError):
    def __init__(self, message: str = "Unknown water error") -> None:
        super().__init__(message)


def r_pe() -> None:
    raise PlantError("The tomato plant is wilting!")


def r_we() -> None:
    raise WaterError("Not enough water in the tank!")


def ft_custom_errors() -> None:
    print("=== Custom Garden Errors Demo ===")

    print("Testing PlantError...")
    try:
        r_pe()
    except PlantError as p:
        print(f"Caught PlantError: {p}")

    print("Testing WaterError...")
    try:
        r_we()
    except WaterError as w:
        print(f"Caught WaterError: {w}")

    print("Testing catching all garden errors...")

    try:
        r_pe()
    except GardenError as g:
        print(f"Caught GardenError: {g}")

    try:
        r_we()
    except GardenError as g:
        print(f"Caught GardenError: {g}")

    print("All custom error types work correctly!")


def main() -> None:
    ft_custom_errors()


if __name__ == "__main__":
    main()
