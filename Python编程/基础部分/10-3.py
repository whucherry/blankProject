'''
#10-4
a = True
filename = "guest_book.txt"

while a:
    name = input("Please input you name:")
    hello = print("Hello!"+name)
    with open(filename, "a") as file_object:
        file_object.write("user has been visited my program\n")
    if name == "quit":
        break
'''

a = True
filename = "reason_file"

while a:
    reason = input("Please tell me the reason of programming:")
    with open(filename,"a") as file_object:
        file_object.write(str(reason))
    if reason == "quit":
        break
