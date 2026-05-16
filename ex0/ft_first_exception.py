def input_temperature(temp_str: str) -> int:
    return int(temp_str)


def test_temperature() -> None:
    temp_str = "25"
    temp_str1 = "abc"
    print("=== Garden Temperature ===")
    print(f"Input data is '{temp_str}'")
    try:
        temp = input_temperature(temp_str)
        print(f"Temperature is now {temp}°C")
    except Exception as e:
        print(f"Caught input_temperature error: {e}")
    print(f"Input data is '{temp_str1}'")
    try:
        temp1 = input_temperature(temp_str1)
        print(f"Temperature is now {temp1}°C")
    except Exception as e:
        print(f"Caught input_temperature error: {e}")
    print("All tests completed program didn't crash!")


def main() -> None:
    test_temperature()


if __name__ == "__main__":
    main()
