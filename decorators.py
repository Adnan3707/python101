def add_milk(func):
    def wrapper():
        print('added Milk for tea')
        return func()
    return wrapper
def filter(func):
    print('pour in cup and enjoy')
    return func()

@filter
@add_milk
def boil():
    print('Boil Water')


def capt(func):
    def wrapper(f_name, l_name):
        first = f_name.capitalize()
        last = l_name.capitalize()
        return func(first, last)
    return wrapper

@capt
def hello(first, last):
    print('hello ' + first + ' ' + last)
