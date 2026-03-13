try:
    files=open('read.txt','r')
    print(files.read())
    files.close()
except FileNotFoundError:
    print("file not exist")
