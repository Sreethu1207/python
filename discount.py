amount =30
if amount>=100:
    discount=amount*20/100
    amount=amount-discount
    print(amount)
elif amount>=50 and amount<100:
    discount=amount*10/100
    amount = amount - discount
    print(amount)
else:
    discount=amount*3/100
    amount = amount - discount
    print(amount)