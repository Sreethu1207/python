def letters():
    string=input("enter a string")
    upper=0
    lower=0
    for i in string:
        if i.isupper():
            upper+=1
        if i.islower():
            lower+=1
    print("uppercase:",upper)
    print("lowercase:",lower)


letters()

