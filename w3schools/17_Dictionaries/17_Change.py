print("Change Dictionary items")

my_car = {
    "brand" : "Subaru",
    "model" : "Outback",
    "year" : 2020
}

print('Base.', my_car)

print("Use Update method.")

my_car.update({"year": 2026})

print("Updated.", my_car)

print("Update with direct access.")

my_car["model"] = "Crosstrek"

print('Updated', my_car)
