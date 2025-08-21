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

9-8
class Privileges():
    def __init__(self):
        self.privileges = ["can add post","can delete post","can ban user"]
    def show_privileges(self):
        print("The admin has "+self.privileges[0]+","+self.privileges[1]+","+self.privileges[2])
