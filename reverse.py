def reverse():
    list1=[]
    while True:
        words = input("enter the words:")
        if words=="stop":
            break
        else:
            rev=words[::-1]
            list1.append(rev)
            print(" ".join(list1))


reverse()
