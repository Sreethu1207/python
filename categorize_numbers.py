def categorize_numbers():
    numbers=[2,15,7,60,25,80]
    categorized=[]
    for i in numbers:
        if i<10:
            categorized.append("small")
        elif i>=10 and i<=50:
            categorized.append("medium")
        elif i>50:
            categorized.append("large")
        else:
            print("invalid")
    print(numbers)
    print(categorized)


categorize_numbers()