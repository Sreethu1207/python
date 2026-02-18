Username=input("enter a username")
if Username.isalnum():
    if Username[0].isalpha():
        pass
    else:
        print("username must starts with a letter")
else:
    print("username must be alpha numeric string")