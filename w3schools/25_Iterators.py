print ("Iterators")

print("With a tuple")

my_tuple = ("apple", 'banana', 'cherry')

my_it = iter(my_tuple)

print(next(my_it))
print(next(my_it))
print(next(my_it))
# print(next(my_it)) # will throw an error after the end of the iterable

for x in my_tuple :
    print(x)

print("With strings")

banana_str = "banana"

my_it = iter(banana_str)

print(next(my_it))
print(next(my_it))
print(next(my_it))
print(next(my_it))
print(next(my_it))
print(next(my_it))

for a in "banana" :
    print(a)

print("Custom")

class MyNumbers :
    def __iter__(self):
            self.a = 1
            return self

    def __next__(self) : 
        if self.a <= 4 :
            x = self.a
            self.a += 1
            return x
        else : 
            raise StopIteration

myclass = MyNumbers()
myiter = iter(myclass)

print(next(myiter))
print(next(myiter))
print(next(myiter))
print(next(myiter))
# print(next(myiter)) # this will raise an exception