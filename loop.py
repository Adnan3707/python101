num = int(input('Enter a number between 1 - 10'))
while num < 1 or num >10 :
    print(f'{num} is not a valid num')
    num = input('Enter a number between 1 - 10')
print(f'{num} is a valid number')

# For Loop

for x in range(1,11):
    print(x)

for x in reversed(range(1,11)):
    print(x)
    
#  Break and Continue
for i in range(1,10):
    if i == 3:
        continue
    print(i)