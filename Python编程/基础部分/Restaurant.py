#9-1,9-4
class Restaurant():
    def __init__(self,restaurant_name,cuisine_type):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type
        self.number_served = 0
    def describe_restaurant(self):
        print(self.restaurant_name,self.cuisine_type)
    def open_restaurant(self):
        print("The restaurant is open")
    def read_number(self):
        print("The restaurant has "+str(self.number_served))
    def set_number_served(self,num):
        self.number_served = num
    def increment_number_served(self,nums):
        self.number_served += nums

class IceCreamStand(Restaurant):
    def __init__(self,restaurant_name,cuisine_type):
        super().__init__(restaurant_name,cuisine_type)
        self.flavors = ['apple','banana','peach']
        print(self.flavors)

icecream = IceCreamStand('fire','o')