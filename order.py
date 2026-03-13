def orders():
    bill=0
    order=input("Small Pizza: Rs.150\n Medium Pizza: Rs. 200 \nLarge Pizza: Rs 250\nPepperoni for Small Pizza: Rs. 20\nPepperoni for Medium or Large Pizza: Rs. 30\nExtra cheese for any size pizza: Rs. 10\nenter the pizza size(small/medium/large):")

    if order=="small":
       bill=bill+150
    elif order=="medium":
        bill=bill+200
    elif order=="large":
        bill=bill+250
    else:
        print("invalid order")
        return
    pepperoni = input("if you want pepperoni(y/n):")
    if pepperoni=='y':
        if order=='small':
            bill=bill+20
        else:
            bill=bill+30
    cheese= input("if you want extra cheese(y/n):")
    if cheese=='y':
        bill=bill+20
    print('total bill:',bill)

orders()


