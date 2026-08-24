class Car:
    def  __init__(self,model,year,config):
      self.model=model
      self.year=year
      self.config=config
    def details(self):
        print(f'Model is {self.model} purchased on  {self.year} and is {self.config}')

obj= Car('Grand Vitara',2024,'2wd')
obj.details()

# Class Variable
# Share Data Among All Objects 
class Junaid:
    car=1
    def __init__(self):
        Junaid.car += 1
        pass
    def cars(self):
        print(f'Total CArs {self.car}')

poki = Junaid()
juniPoik = Junaid()
juniPoik.cars()

# Inheritance
class Animal:
    def __init__(self,name):
        self.name=name
        self.is_alive = True
    def eat(self):
        print(f'{self.name} is eating')
class Dog(Animal):
    pass
dog=Dog('Buster')
print(dog.name)
dog.eat()
