# conditional expressions
num = 5
a = 6
b = 7
old =17

result = a if a > b else b
print(result)

age = "Child" if old <= 18 else "Adult"
print(age)

score = 70
if score>90:
    print('A grad')
elif score>70:
    print('B grade')
elif score>50:
    print('C Grade')
else:
    print("D grade")
    
    
if not 33 == 33 :
    print('True')
else:
    print("False ")