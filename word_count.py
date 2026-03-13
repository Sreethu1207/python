file=open('file.txt','r')
data=file.read()
print(data)
words=data.split(" ")
print(words)
count={}
for i in words:
    if i in count:
        count[i]=count[i]+1
    else:
        count[i]=1
print(count)
file.close()






