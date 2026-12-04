print("Remove")

my_car = {
    "brand" : "Subaru",
    "model" : "Outback",
    "year" : 2020,
    "del" : "to be delete",
    "extra" : 1234,
    "whatever" : "Stuff"
}

print(my_car)

removed = my_car.pop('extra')

print("removed", removed)

print(my_car)

popped = my_car.popitem() 

print("remove last item", popped)

del my_car["del"]

print("removed item with 'del' keyword", my_car)

my_car.clear()

print("Clear contents of a dictionary.",  my_car)

