name = input('Enter Name: ')
account = input('Enter Account Number: ')
payment = input('Enter Payment Amount: ')

#Name Validation

name_stripped = name.strip()

if name_stripped == "":
    name_display = "Cannot be blank"
elif len(name_stripped) < 3:
    name_display = "Name too short"
elif not name_stripped.isalpha():
    name_display = "Name must be alphabetic"
else:
    name_display = name_stripped + " Valid ✅"

#Account Numb Validation

account_stripped = account.strip()

if account_stripped == "":
    account_display = "Account number cannot be blank"
elif not account_stripped.isdigit():
    account_display = "Account number must be numeric"
elif len(account_stripped) != 9:
    account_display = "Account number must be 9 digits"
else:
    account_display = account_stripped + " Valid ✅"

#Payment Amount Validation

payment_stripped = payment.strip()

if payment_stripped == "":
    payment_display = "Payment cannot be blank"
else:
    try:
        payment = float(payment_stripped)

        if payment < 0:
            payment_display = "Payment cannot be negative"
        elif payment == 0:
            payment_display = "Payment cannot be zero"
        else:
            payment_display = f"{payment:.2f} Valid ✅"

    except ValueError:
        payment_display = "Payment cannot be black"

print("\nName: " + name_display)
print("Account Number: " + account_display)
print("Payment Amount: " + payment_display)
