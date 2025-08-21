with open("learning_python.txt") as file_object:
    '''
    #第一次打印
    contents = file_object.read()
    print(contents)
    #第二次打印
    for line in file_object:
         print(line.rstrip())
    '''
    lines = file_object.readlines()
    for line in lines:
        a = line.replace("python","c")
        print(a.rstrip())

