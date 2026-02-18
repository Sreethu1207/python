def even():
    list1 = [2, 4, 5, 1, 6, 7, 9, 10]
    highest=list1[0]
    for i in list1:
        if i%2==0 and i>list1[0]:
            highest=i
    print(highest)

even()

