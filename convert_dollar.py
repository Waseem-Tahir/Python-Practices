# convert the dollar amount to euro
exchange_rate=0.85
def convert_dollar(dollar):
    euro=dollar*exchange_rate
    return euro
dolar=float(input("enter the dollar amount : "))
print(f"the enter dollar amount is approximately {convert_dollar(dolar)} euros")
