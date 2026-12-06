print("Copy")

my_car = {
    "brand" : "Subaru",
    "model" : "Outback",
    "year" : 2020
}

print(my_car)

new_car = my_car.copy()

print(new_car)

print(my_car == new_car)
print(my_car is new_car)

another_car = dict(my_car)

print(another_car)

print(my_car == another_car)
print(my_car is another_car)
