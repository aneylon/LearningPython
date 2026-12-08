print("Methods")

print("Clear")

test = {
    "one" : 1
    ,2 : "Two"
}
print(test)
test.clear()
print(test)

print("Copy")

test = { "one" : 1, 2 : "Two"}
test_two = test.copy() 
print(test,test_two)

print("From Keys")

keys = ('one', 'two', 'three')
values = 0

fromKeys = dict.fromkeys(keys,values)
print(fromKeys)

print("Get")
print(test.get("one"))

print("Items")
print(test.items())

print("Keys")
print(test.keys())

print("Pop")
popped = test.pop(2)
print(test, popped)

print("Pop Item")

popped_two = test.popitem()
print(test, popped_two)

print("Set Default")
# Set key and value if it does not exist.
test.setdefault(3, "three")
print(test)

print("Update")

test.update({"four" : 4})
print(test)

print("Values")
print(test.values())
