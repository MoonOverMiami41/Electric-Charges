firstKWrate=7.633
overKWrate=9.259
kwh=float(input("Enter the KW hours used: "))
if kwh<=1000:
    amountOwed=(kwh*firstKWrate)/100
    amountOwed=(round(amountOwed,2))
else:
    amountOwed=(1000*firstKWrate)/100 + (kwh-1000)*overKWrate/100
    amountOwed=(round(amountOwed,2))
print("Amount owed is $",amountOwed)
