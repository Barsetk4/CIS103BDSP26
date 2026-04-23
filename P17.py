import random

def generate_lottery_numbers(max_num, count):
    """Generate unique random numbers from 1 to max_num, sorted."""
    numbers = random.sample(range(1, max_num + 1), count)
    numbers.sort()
    return numbers

def powerball():
    numbers = generate_lottery_numbers(69, 5)
    print("Power Ball", end=" ")
    print(", ".join(map(str, numbers)))

def mega_million():
    numbers = generate_lottery_numbers(70, 5)
    print("Mega Million", end=" ")
    print(", ".join(map(str, numbers)))

def lucky_day_lotto():
    numbers = generate_lottery_numbers(45, 5)
    print("Lucky Day Lotto", end=" ")
    print(", ".join(map(str, numbers)))

def lotto():
    numbers = generate_lottery_numbers(52, 6)
    print("Lotto", end=" ")
    print(", ".join(map(str, numbers)))

def display_menu():
    print("\n1. Powerball")
    print("2. Mega Million")
    print("3. Lucky Day lotto")
    print("4. Lotto")
    print("9. Quit")

def main():
    choice = 0

    while choice != 9:
        display_menu()

        try:
            choice = int(input("\nEnter your selection: "))

            if choice == 1:
                powerball()
            elif choice == 2:
                mega_million()
            elif choice == 3:
                lucky_day_lotto()
            elif choice == 4:
                lotto()
            elif choice == 9:
                print("Thank you for using the lottery number generator!")
                break
            else:
                print("Error: Invalid menu selection. Please choose 1-4 or 9.")
                input("\nHit enter key to return to menu")
                continue

            input("\nHit enter key to return to menu")

        except ValueError:
            print("Error: Please enter a valid number.")
            input("\nHit enter key to return to menu")

if __name__ == "__main__":
    main()
