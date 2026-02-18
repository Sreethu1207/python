def calculate_discount(price,customer_type,coupon=None):
    if customer_type=="regular":
        discount = price * 5 / 100
        price = price - discount
        if coupon=="SAVE10":
            discount=price*5/100
            price=price-discount
    elif customer_type=="premium":
        discount = price * 10 / 100
        price = price - discount
        if coupon == "SAVE10":
            discount = price * 10 / 100
            price = price - discount
    elif customer_type=="vip":
        discount = price * 20 / 100
        price = price - discount
        if coupon == "SAVE10":
            discount = price * 20 / 100
            price = price - discount
    print(price)


calculate_discount(1000,"vip",coupon="SAVE10")

