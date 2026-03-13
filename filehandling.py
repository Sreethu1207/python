# # read
# files=open('demo.txt','r')
# # print(files.read())
# # print(files.read(3))
# # print(files.readline())
# print(files.readlines())
# files.close()
#
# demo=open(r'C:\Users\sreet\OneDrive\Desktop\demo1.txt','r')
# print(demo.read())
# demo.close()

# write
# demo1=open(r'C:\Users\sreet\OneDrive\Desktop\demo2.txt','w')
# demo1.write("demo")
# demo1.writelines(['helloo','welcome'])
# demo1.close()

# append
# demo2=open(r'C:\Users\sreet\OneDrive\Desktop\demo2.txt','a')
# demo2.write("\n demo data")
# demo2.write("\n helloo")
# demo2.writelines(['\nhai','welcome'])
# demo2.close()

# r+ mode do both read and write operation
# demo3=open('demo.txt','r+')
# print(demo3.read())
# demo3.write("\nappend new contend")
# print(demo3.read())
# demo3.close()

# remove
# import os
# os.remove(r'C:\Users\sreet\OneDrive\Desktop\demo1.txt')

with open('demo.txt','r') as f:    # files automatically closes
    data=f.read()
    print(data)

# seek() mode


