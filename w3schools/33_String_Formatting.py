print("String Formatting")

text = f"A simple f string"

print(text)

price = 59

price_string = f"The price is {price} dollars"

print(price_string)

price_mod = f"The price is {price:.2f} dollars"

print(price_mod)

price_operations = f"The price is {20 * 32} dollars"

print(price_operations)

price_conditional = f"The price is {'Expensive' if price > 50 else 'Cheap'}"

print(price_conditional)

fruit = "pears"

price_methods = f"I love {fruit.upper()}"

print(price_methods)

def feetToMeters (val) :
    return val * .3048

price_func = f"The plane is flying at {feetToMeters(30000)} meters altitude."

print(price_func)

thousands = 234567890

price_big = f"The price is {thousands:,} dollars"

print(price_big)

print("format() is the old way")

# TODO : add format() examples.