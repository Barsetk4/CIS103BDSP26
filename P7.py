def main():
    print('============================================')
    print('    Imperial to metric Converter    ')
    print('============================================\n')

def mi_to_km():
    mi = float(input('Enter distance in miles:  '))
    km = mi * 1.609344
    print(f'{mi:.3f} miles = {km:.3f} kilometers \n')

def pound_to_kilo():
    pound = float(input('Enter weight in pounds: '))
    kilo = pound * 0.45359237
    print(f'{pound:.3f} pound = {kilo:.3f} kilograms \n')

def fhrt_to_clcus():
    fhrt = float(input('Enter temperature in fahrenheit: '))
    clcus = (fhrt - 32) * 5/9
    print(f'{fhrt:.3f} fahrenheit = {clcus:.3f} celsius \n')

main()
mi_to_km()
pound_to_kilo()
fhrt_to_clcus()
