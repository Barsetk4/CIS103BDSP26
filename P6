# ARSEN BODNARUK
cal_per_min = 4.33
print('Calories Burned table\n')

again = 'y'

while again.lower() == 'y':

    valid = False
    while not valid:
        user_input = input('Enter running minutes: ').strip()

        if user_input == '':
            print('Minutes cannot be blank')
            continue

        try:
            max_min = int(user_input)
        except ValueError:
            print('Minutes must be a number')
            continue

        if max_min <= 5:
            print('Minutes must be greater than 5')
            continue

        valid = True

    minutes = 5
    while minutes <= max_min:
        calories = minutes * cal_per_min
        print(f'minutes: {minutes} calories: {calories:.2f}')
        minutes += 5

    again = input('Again y/n: ').strip().lower()
    if again == 'y':
        print()

print('----done')
