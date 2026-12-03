print("Add")

my_car = {
    "brand" : "Subaru",
    "model" : "Outback",
    "year" : 2020
}

print("Start", my_car)

my_car['color'] = 'red'

print("Updated", my_car)

print("Use update method")

my_car.update({"wheels" : 4})

print("Used .update()", my_car)