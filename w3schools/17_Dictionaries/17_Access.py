print("Dictionary Access")

my_car = {
    "brand" : "Subaru",
    "model" : "Outback",
    "year" : 2020
}

print("Access by key : ", my_car["year"])

print("Access with get : ", my_car.get("year"))

print("Get Keys : ", my_car.keys())

print("Add Key")

my_car["color"] = "Silver"

print(my_car)

print("Get Values", my_car.values())

print("Get Items :", my_car.items())

print("Check for existence of a key")

if("model" in my_car) :
    print(my_car['model'])

if("other" in my_car) :
    print(my_car["other"])
else :
    print("other not in this dictionary")