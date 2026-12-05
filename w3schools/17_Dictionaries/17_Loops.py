print("Dictionary Loops")

my_car = {
    "make" : "Subaru",
    "model" : "Outback",
    "year" : 2020
}

print("Keys and values with no methods.")

for x in my_car :
    print(x,":", my_car[x])

print("Values")

for value in my_car.values() :
    print(value)

print("Keys")

for key in my_car.keys() :
    print(key)

print("Keys and Values via items.")

for x,y in my_car.items() :
    print(x,y)