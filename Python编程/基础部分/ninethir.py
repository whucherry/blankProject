'''
from collections import OrderedDict

a = OrderedDict()
a["c"] = "country"
a["a"] = "apple"
a["m"] = "mine"
for dan,nei in a.items():
    print(dan + " is means" +nei)
'''

from random import randint

class Die():
    def __init__(self,sides = 6):
        self.sides = sides
    def roll_die(self):
        print(randint(1,self.sides))

a = Die(20)
print(a.roll_die())

