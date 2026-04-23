print('--Program Start')
print('Table codes: A=add, S=subtract, M=multiple, D=divide')
code = input('Select table code: ').strip().upper()
number = float(input('Enter number for table: '))

if code =="A":
    operation ="Add"
    symbol = "+"
elif code == "S":
    operation = "Subtract"
    symbol = "-"
elif code == "M":
    operation = "Multiple"
    symbol = "*"
elif code == "D":
    operation = "Divide"
    symbol = "/"
else:
    print("Invalid table code entered.")
    exit()

print(operation)

for i in range(1,11):
    if code == "A":
        result = number + i
    elif code == "S":
        result = number - i
    elif code == "M":
        result = number * i
    elif code == "D":
        result = number / i

    print(f"{result:.1f} = {number:.1f} {symbol} {1}")

print("--done")
