user={"sreethu":1234}
try:
    username=input("enter a username")
    password=input("enter password")
    if username in user:
        if password.isdigit() and password in user:
            print("successfully logged in")
        else:
            print("incorrect password")

except ValueError:
    print("enter valid user name")
