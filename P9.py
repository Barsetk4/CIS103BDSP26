# ARSEN BODNARUK
def convert_acres():
    try:
        acres = float(input("Enter acres: "))
        if acres < 0:
            raise ValueError
        hectares = acres * 0.4047
        print(f"{acres} converts to {hectares} hectares")
    except ValueError:
        print("Input error - acres")
    print("----------")

def convert_quarts():
    try:
        quarts = float(input("Enter quarts: "))
        if quarts < 0:
            raise ValueError
        liters = quarts * 0.946353
        print(f"{quarts} converts to {liters} liters")
    except ValueError:
        print("Input error - quarts")
    print("----------")

def convert_fahrenheit():
    try:
        fahrenheit = float(input("Enter Fahrenheit: "))
        kelvin = (fahrenheit - 32) * (5/9) + 273.15
        print(f"{fahrenheit} converts to {kelvin} kelvin")
    except ValueError:
        print("Input error - Fahrenheit")
    print("----------")

again = "y"

while again.lower().strip() == "y":
    print("\nConversion Program\n")
    
    convert_acres()
    convert_quarts()
    convert_fahrenheit()
    
    again = input("again y/n? ")
