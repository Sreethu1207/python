list1 = [1, 2, 3]
try:
    print(list1[6])
except IndexError:
    list1.append("kavya")
    print(list1)

