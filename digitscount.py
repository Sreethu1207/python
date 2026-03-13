def digits():
    digits=["123","abc","4567","12a","789"]
    count=0
    for i in digits:
        if i.isdigit():
            count+=1
    print(count)
digits()