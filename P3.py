price_per_pound = 0.99
pounds = float(input('Number of pounds : '))

if pounds <= 0:
    print('Pound must be greater than zero')
else:
    if pounds >= 10000:
        discount = 0.40
    elif pounds >= 1000:
        discount = 0.30
    elif pounds >= 100:
        discount = 0.20
    elif pounds >= 10:
        discount = 0.10
    else:
        discount = 0.0

    sale = pounds * price_per_pound
    discount_amount = sale * discount
    final_price = sale - discount_amount
    print('***** SUMMARY *****')
    print('Number of pounds : ', pounds)
    print('Gross sales : ', sale)
    print('Discount : ', discount_amount)
    print('Final Amount : ', final_price)
