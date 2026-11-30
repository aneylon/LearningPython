print("Dictionaries")

this_dict = {
    "brand" : "Ford",
    "model" : "Mustang",
    "year" : 1234,
    "year" : 1964, # duplicates overwrite previous entries,
    "colors" : ['red', 'white', 'blue']
}

print(this_dict)

print(this_dict["brand"])

print(len(this_dict))

print(type(this_dict))

print(dict(name = "John", age = 36, country = "Norway"))