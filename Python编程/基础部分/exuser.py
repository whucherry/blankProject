from user import User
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
