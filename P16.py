def recursive_sum(n):
    if n == 0:
        return 0
    if n == 1:
        return 1
    return n + recursive_sum(n-1)

def get_addct_str(n):
    if n == 1:
        return "1"
    return f"{n}+{get_addct_str(n-1)}"

def main():
    print("*** sum up numbers ***")

    another ="y"
   
    while another.lower()== "y":
        num_input = input("enter number:")

        try:
            num = int(num_input.strip())

            if num < 0:
                print("number cannot be negative")
            else:
                total = recursive_sum(num)
                addiction_str = get_addct_str(num)
                print(f"{addiction_str} = {total}")

        except ValueError:

            print("invalid input detected")

        another = input("another number (y/n): ")

    print("*** done ***")

if __name__ == "__main__":
    main()
