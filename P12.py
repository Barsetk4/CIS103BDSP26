def int_to_roman(num):
    val_map = [
        (1000, "M"), (900, "CM"), (500, "D"), (400, "CD"),
        (100, "C"), (90, "XC"), (50, "L"), (40, "XL"),
        (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")
    ]

    result = ""
    for value, symbol in val_map:
        while num >= value:
            result += symbol
            num -= value
    return result


def main():
    roman_dict = {}

    print("Decimal to Roman Numeral Converter")
    print("----------------------------------")

    while True:
        print("\nEnter numbers (enter 0 or negative number to finish this session)")
        user_input = input("Enter a number: ").strip()

        if user_input == "":
            print("Input cannot be blank.")
            continue

        try:
            number = int(user_input)
        except ValueError:
            print("Invalid input. Please enter an integer.")
            continue

        if number <= 0:
            print("Session ended.")
            break

        if number in roman_dict:
            print(f"{number} -> {roman_dict[number]}")
        else:
            roman_value = int_to_roman(number)
            print(f"{number} is not in the dictionary yet.")
            
            choice = input("Would you like to add it? (y/n): ").strip().lower()
            if choice == "y":
                roman_dict[number] = roman_value
                print(f"Added: {number} -> {roman_value}")
            else:
                print(f"Roman numeral is: {roman_value} (not saved)")


if __name__ == "__main__":
    main()
