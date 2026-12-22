print("Try, Except")

try :
    print(x) # x is undefined so it will throw an error
except NameError :
    print('A name error exception!')
except :
    print('Other exception')
else :
    print('Do something if there is no exception')
finally :
    print('Do something at the end no matter what')

raise Exception("A custom Exception!")