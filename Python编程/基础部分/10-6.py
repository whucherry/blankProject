'''
#10-6
first_num = input("\n First number:")
second_num = input("Second number:")
try:
    answer = int(first_num) + int(second_num)
except ValueError:
    print("You can't add str and int")
else:
    print(answer)
'''
import json

'''
#10-7
print("Give me two number.I'll add them")
print("Enter 'q' to quit.")

while True:
    first_num = input("\n First number:")
    if first_num == "q":
        break
    second_num = input("Second number:")
    if second_num == "q":
        break
    try:
        answer = int(first_num)+int(second_num)
    except ValueError:
        print("You can't add str and int")
    else:
        print(answer)
'''

#10-8
'''
#新建文件，添加内容
filename1 = "cats.txt"
filename2 = "dogs.txt"
with open(filename1,"w") as file_object1:
    file_object1.write("mimi\n")
    file_object1.write("batiao\n")
    file_object1.write("duoduo")
with open(filename2,"w") as file_object2:
    file_object2.write("xiaoyang\n")
    file_object2.write("wangwang\n")
    file_object2.write("xiaohuang")

#读取文件内容
try:
    with open("book/cats.txt") as file1:
        contents1 = file1.read()
    with open("dogs.txt") as file2:
        contents2 = file2.read()
except FileNotFoundError:
    pass
else:
    print(contents2)
    print(contents1)
'''

'''
#10-10
with open("book.txt") as file_object:
    contents = file_object.read()
    num = contents.lower().count("the")
    print(num)
'''

'''
#10-11
favorite_number = input("Please tell me your favorite number:")
filename = "10-11.json"
with open(filename,"w") as file_object:
    json.dump(favorite_number,file_object)
with open(filename) as f_obj:
    numbers = json.load(f_obj)
    print("I know you favorite number!It's "+numbers)
'''

'''
#10-12
import json
filename = "usernumber.json"
try:
    with open("usernumber.json") as f:
        f_num = json.load(f)
except json.decoder.JSONDecodeError:
    f_num = input("Please tell me your favorite number:")
    with open(filename,"w") as f:
        json.dump(f_num,f)
        print("We'll remember you favorite number "+f_num+"!")
else:
    print("Welcome back!you favorite number is "+f_num)
'''

#10-13
import json
def get_stored_username():
    filename = 'usernumber.json'
    try:
        with open(filename) as f_obj:
            username = json.load(f_obj)
    except FileNotFoundError:
        return None
    else:
        return username
def get_new_username():
    username = input("What's you name?")
    filename = 'usernumber.json'
    with open(filename, "w") as f_obj:
        json.dump(username, f_obj)
    return username
def greet_user():
    #问候用户，并指出其名字
    username = get_stored_username()
    a = input("Are this username is right?")
    if a == "yes":
        print("Welcome back,"+username+"!")
    else:
        username = get_new_username()
        print("We'll remember you when you come back ," + username + "!")

greet_user()

