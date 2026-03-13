def arraychallenge(arr):
    min_price=arr[0]
    max_profit=0
    for i in arr:
       if i<min_price:
           min_price=i
       profit=i-min_price
       if profit>max_profit:
           max_profit=profit
    print(max_profit)

arraychallenge([44,30,24,32,35,30,40,38,15])