print("None")

nope = None

print(nope)

print("Type", type(nope))

# if (nope is None ) :
if (nope is not None ) :
    print("No result yet")
else :
    print("Result is ready")

print("Boolean", bool(None))

def someFunc () :
    x = 'stuff'

result = someFunc()
print('Functions without a return statement return None by default.', result)