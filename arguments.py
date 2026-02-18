def demo(a, b):
    c = a + b
    return c


print(demo(10, 5))
a = demo(14, 56)
print(a)


# positional arguments
def demo2(a, b):
    c = a + b
    print(c)


demo2(10, 5)


# keyword arguments
def key(b, a):
    c = a + b
    print(c)


key(a=18, b=29)


# default arguments
def demo3(a, b, c=0, d=0):
    print(a, b, c, d)


demo3(10, 20, 30)


# Arbitary keyword arguments
def demo4(a, b, **args):
    print(a, b, args)


demo4(a=4, b=5, c=10, d=67)


# Arbitary positional arguments
def demo5(a, b, *args):
    print(a, b, args)


demo5(10, 30, 40, 34)
