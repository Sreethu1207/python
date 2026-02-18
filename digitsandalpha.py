a="alp123.a_aa"
alphabets=""
digits=""
others=""
for i in a:
    if i.isalpha():
        alphabets=alphabets+i
    elif i.isdigit():
        digits=digits+i
    else:
        others=others+i
print(alphabets)
print(digits)
print(others)




