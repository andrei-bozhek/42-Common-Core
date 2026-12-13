def input_temperature(temp_str: str) -> int:
    print(f"Input data is '{temp_str}'")
    temp_int = int(temp_str)
    if (temp_int < 0):
        raise ValueError(f"{temp_int}°C is too cold for plants (min 0°C)")
    if (temp_int > 40):
        raise ValueError(f"{temp_int}°C is too hot for plants (max 40°C)")
    print(f"Temperature is now {temp_int}°C\n")
    return temp_int


def test_temperature() -> None:
    for temp_str in ("25", "100", "-50", "abc"):
        try:
            input_temperature(temp_str)
        except ValueError as error:
            print(f"Caught input_temperature error: {error}\n")


def main() -> None:
    print("=== Garden Temperature Checker ===\n")
    test_temperature()
    print("All tests completed - program didn't crash!")


if __name__ == "__main__":
    main()
