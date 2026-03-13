# with open('string.txt','r+') as files:
#     data = files.read()
#     files.write("Sreethu sudheer")
#     print(len(data))
#     wordcount=(len(data.split()))
#     print(wordcount)


with open('string.txt','r') as files:
    data = files.read()
    print(len(data))
    wordcount=(len(data.split()))
    print(wordcount)
