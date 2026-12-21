print("User Input")

print("Enter your name : ")
name = input()
print("Hey", name)

age = input("What is your age : ")

print(f"Age : {age}")

print("Multiple Inputs")

color = input("What is your favorite color? : ")
animal = input("What is your favorite animal? : ")
number = input("What is your favorite number? : ")

print(f"{number} {color} {animal}")

print("Input validation")

testing = True
while(testing) :
    sum_num = input("Enter a number : ")
    try : 
        sum_num = float(sum_num)
        testing = False
    except :
        print("That ain't no number I never herd of!1!!")

print("Good Jorb!")