import time

a = [1, 2]
b = [1, 2]
c = a

print(a == b)
print(a is b)
print(a is c)

def func(x=[]):
    x.append(1)
    return x

print(func())
print(func())
print(func())

def args_kwargs(x,*args,**kwargs):
    print(f'args:{args} and kwargs {kwargs}')
    
args_kwargs(1,23,33,44,23,45,6,a=1,b=2)

def timer(f):
    def wrapper(*args,**kwargs):
        start = time.time()
        rv = f()
        total = time.time() - start
        print(f'total time {total}')
        return rv
    return wrapper

@timer
def test():
    for _ in range(10000000):
     pass
test()

@timer
def test2():
    time.sleep(2)
    
test2()

x = 10

def outer():
    x = 20

    def inner():
        nonlocal x
        x += 5
        print(x)

    inner()
    print(x)

outer()
print(x)