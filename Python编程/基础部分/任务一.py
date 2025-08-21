# 将for循环内的数转换成列表导出
'''b = []
for i in range(1,100001):
    a = i
    b.append(a)
print(sum(b))
'''


'''
#以预设的current_users为准，所以4行是将new_users转换成预设列表
current_users = ['1','2','3','John','admin']
new_users = ['6','2','9','JOHN','admin']
for user in new_users:
    if user.title() in current_users:
        print("Sorry,the user is be used.You need to input a new user")
    else:
        print("Congratulations,this user is not be used")
'''


'''
#while循环不是很明白
responses = {}
travel = True
while travel:
    name = input("please input your name:")
    dream_place = input("If you could visit one place in the world,where would you go?:")
    responses[name] = dream_place
    asking = input("who want talk your dream?")
    if asking == "no":
        travel = False

for name,dream_place in responses.items():
    print(name+"'s dream place is "+dream_place)
'''


'''
def make_graet(unchanged_magicians,magicians):
    while unchanged_magicians:
        current_magicians = unchanged_magicians.pop()
        print("Printing magicians:"+current_magicians)
        magicians.append(current_magicians)

def show_magicians(magicians):
    print("\nShow now magicians:")
    for magician in magicians:
        print("the Great "+magician)


unchanged_magicians = ['a','b','c']
magicians = []
make_graet(unchanged_magicians[:],magicians)
show_magicians(magicians)
'''

'''
#类入门01,9-3,9-5,9-7
class User():
    def __init__(self,first_name,last_name,age=13,interest='fishing'):
        self.first_time = first_name
        self.last_time = last_name
        self.age = age
        self.interest = interest
        self.login_attempts = 0
    def describe_user(self):
        print("Your name is "+self.first_time+self.last_time+",and your age is "+str(self.age)+
        ",your interest is "+self.interest)
    def greet_user(self):
        print("Hello, "+ self.first_time+self.last_time)
    def increment_login_attempets(self):
        self.login_attempts += 1
        print(self.login_attempts)
    def reset_login_attempets(self):
        self.login_attempts = 0
        print(self.login_attempts)

class Admin(User):
    def __init__(self,first_name,last_name,age=13,interest='fishing'):
        super().__init__(first_name,last_name,age,interest)
        self.privileges = Privileges()


b = Admin("lin","zixiao")
b.show_privileges()

a = User("jiang","rou")
print(a.describe_user())
print(a.greet_user())
print(a.increment_login_attempets())
print(a.reset_login_attempets())
'''

'''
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
'''

'''
9-8
class Privileges():
    def __init__(self):
        self.privileges = ["can add post","can delete post","can ban user"]
    def show_privileges(self):
        print("The admin has "+self.privileges[0]+","+self.privileges[1]+","+self.privileges[2])

a = Admin("lin","zixiao")
a.privileges.show_privileges()
'''

#9-9
class Car():
    def __init__(self,make,model,year):
        self.make = make
        self.model = model
        self.year = year
        self.odometer_reading = 0
    def get_descriptive_name(self):
        long_name = str(self.year)+""+self.make+""+self.model
        return long_name.title()
    def read_odometer(self):
        print("This car has "+str(self.odometer_reading)+" miles on it.")
    def update_odometer(self,mileage):
        if mileage >=self.odometer_reading:
            self.odometer_reading = mileage
        else:
            print("You can't roll back an odometer")
    def increment_odometer(self,miles):
        self.odometer_reading +=miles

class Battery():
    def __init__(self,battery_size = 70):
        self.battery_size = battery_size
    def describe_battery(self):
        print("This car has a"+str(self.battery_size)+"-Kwh")
    def get_range(self):
        if self.battery_size ==70:
            range =240
        elif self.battery_size == 85:
            range = 270
        message = "This car can go on "+ str(range)
        message += " miles on a full charge"
        print(message)
    def upgrade_battery(self):
        if self.battery_size != 85:
            self.battery_size = 85


class ElectricCar(Car):
    def __init__(self,make,model,year):
        super().__init__(make,model,year)
        self.battery = Battery()

a = ElectricCar("tesle","a","23")
a.battery.get_range()
a.battery.upgrade_battery()
a.battery.get_range()















































