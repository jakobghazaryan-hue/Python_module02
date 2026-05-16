def input_temperature(temp_str: str) -> int:
    n = int(temp_str)
    if n > 40:
        raise Exception(f"{n}°C is too hot for plants (max 40°C)")
    elif n < 0:
        raise Exception(f"{n}°C is too cold for plants (min 0°C)")
    return n


def test_temperature() -> None:
    print("=== Garden Temperature Checker ===")
    temp_str = ["25", "-1", "42", "abc"]
    for i in temp_str:
        print(f"Input data is '{i}'")
        try:
            temp = input_temperature(i)
            print(f"Temperature is now {temp}°C")
        except Exception as e:
            print(f"Caught input_temperature error: {e}")
    print("All tests completed - program didn't crash!")


def main() -> None:
    test_temperature()


if __name__ == "__main__":
    main()
