def getinput(msg):
    xin = float(input(msg))
    return xin

def main():
    print('\n' * 3)

    AssessmentLevel = 0.10
    HomeOwnerEx = 500.43
    SeniorCEX = 357.45

    PropertyValue = getinput("Enter value of property: ")
    LocalTaxRate = getinput("Enter local tax rate: ")
    StateEqualizer = getinput("Enter state equalizer rate: ")

    print('\n' * 3)

    AssessedValue = PropertyValue * AssessmentLevel
    EqualizedValue = AssessedValue * StateEqualizer
    TaxRateDecimal = LocalTaxRate / 100.0
    PropertyTaxBefore = EqualizedValue * TaxRateDecimal

    TotalPropertyTax = PropertyTaxBefore - HomeOwnerEx - SeniorCEX

    print('\n' * 2)
    print('Property tax due: $', round(TotalPropertyTax))
    print('\n' * 2)

main()
