print("Modules")

import My_Module


My_Module.greeting("Dude")

print(My_Module.person_one["age"])

import My_Module as mm

mm.greeting("man")

import platform

print(platform.system())

# print(dir(platform))

from My_Module import other

print(other)
