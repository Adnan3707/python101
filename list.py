fruit = ["apple",'orange','coconut']
print(fruit)

for x in fruit:
    print(x)

print(len(fruit))

print('apple' in fruit)

fruit[0]='pineapple'
print(fruit)

comp = ["Ram","Cpu","MotherBoard"]

print(comp[1])

comp.insert(1,"PowerSupply")
print(comp)
comp.remove("Cpu")
print(comp)

# comp.index("MotherBoard")
# comp.sort(reverse=true)

# ------- Set-----  no dublicates
names ={'adnan','azaan','farooq','yasmeen'}
print('abdal'in names)

# ----- tuples -----------
places =('sopore','bangklore','karnataka')
                      
# Js Methods
# map , filter , push , pop , shift ,unshift ,

comp = ["Ram","Cpu","MotherBoard"]
allComp = [comp + ' Desktop' for comp in comp] 
print(allComp)

nums=[1,3,45,67,77,7,6,55,44,55,555,99,909,809]
filter=[numb for numb in nums if numb % 2 != 0]
print(filter)

names ={'adnan','azaan','farooq','yasmeen'}
family = " ".join(names)
print(family)