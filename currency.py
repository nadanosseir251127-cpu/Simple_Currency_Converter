def get_rate(currency):
    if currency=="dollar":
        return 48.500
    elif currency=="yoro":
        return 52.30
    else:
        return 0
def convert(amount,rate):
  return amount*rate
amount=float(input("Enter amount in EGP: "))
currency=input("choose currency (dollar/yoro): ").lower()
rate=get_rate(currency)

if(rate>0):
    result=convert(amount,rate)
    print(f"The result is: {result:.2f}")
else:
    print("Invalid currency chosen!")
