class car :
    def __init__(self,make,model,year):
        self.make = make
        self.model = model
        self.year= year

    def display_info(self):
        return f"{self.year} {self.make} {self.model}"
    

# my_car = car("Toyota","Camry",2020)
# print(my_car.year)



class Car:
    def __init__(self, make, model, year, vin):
        self.make = make
        self.model = model
        self.year = year
        self.__vin = vin


my = Car("Honda","Civic",2019,"1HGCM82633A123456")

print(my.make)
print(my.__vin)  # This will raise an AttributeError  
