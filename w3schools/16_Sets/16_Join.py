print("Join")

set_one = {'a', 'b', 'c'}
set_two = {1, 2, 3}

print(set_one, set_two)

# can take multiple arguments
set_three = set_one.union(set_two)

print(set_three)

print("pipe |")

# can pipe multiple sets
piped = set_one | set_two

print(piped)

print("Update")

set_one.update(set_two)

print(set_one)

print("Intersection")

fruit_one = {"apple", "orange", "cherry", "banana"}
fruit_two = {"mango", "banana", "papaya", "orange"}

intersected = fruit_one.intersection(fruit_two)

print(intersected)

print("Intersection Update")

fruit_one.intersection_update(fruit_two)

print(fruit_one)


fruit_one = {"apple", "orange", "cherry", "banana"}

print("Difference")

different = fruit_one.difference(fruit_two)

print(different)

print("Difference Update and - operator also work")

print("Symmetric Difference")

sym_dif = fruit_one.symmetric_difference(fruit_two)

print(sym_dif)

print("Update version and ^ operator also work")