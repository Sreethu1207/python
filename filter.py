words=['cat', 'house', 'dog', 'elephant', 'pen']
words1=list(filter(lambda i:len(i)>=5,words))
print(words1)

x="Python is amazing"
x2=list(map(lambda i:len(x.split()),x))
print(x2)

x3=list(map(lambda i:i.upper(),words))
print(x3)









