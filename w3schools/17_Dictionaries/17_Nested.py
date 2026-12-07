print("Nested Dictionaries")

people = {
    "person_one" :    {
        "first_name" : "Steve",
        "last_name" : "Jones",
        "birth_year" : 1958
    },
    "person_two" : {
        "first_name" : "Bob",
        "last_name" : "Jones",
        "birth_year" : 1962
    }
}

print(people)

print(people["person_one"]["first_name"])

print("Loop")

for person, obj in people.items() :
    print (person)
    for aspect in obj :
        print(aspect, ":", obj[aspect])