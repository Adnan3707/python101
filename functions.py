def floats(name,amount):
    print(f'your name is {name} , amount is ${amount: .2f}')

floats('adnan',100.20)

# default arguments
def net_price(price,discount=0,tax=0.05):
    return price*(1-discount)*(1+tax)
print(net_price(500))