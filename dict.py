capital={
    'usa':'washinton',
    'india':'new delhi',
    'pakistan':'islamabad'     
         }
print(dir(capital))

print(capital.keys())
print(capital.items())

for key,value in capital.items():
    print(f'key:- {key} value is :- {value}')