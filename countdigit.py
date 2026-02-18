str="2qwer1342567"
count=0
for i in str:
    if i.isdigit():
        count=count+1
print("digits:", count)

count=0
for i in str:
    if i.isalpha():
        count=count+1
print(count)
