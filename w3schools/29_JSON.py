print("JSON")

import json

some_json = '{"name" : "Steve", "age" : 43, "city" : "Loveland" }'

parsed = json.loads(some_json)

print(parsed["age"])

converted = json.dumps(parsed)

print(converted)

print("Formatting")

example = {
  "name": "John",
  "age": 30,
  "married": True,
  "divorced": False,
  "children": ("Ann","Billy"),
  "pets": None,
  "cars": [
    {"model": "BMW 230", "mpg": 27.5},
    {"model": "Ford Edge", "mpg": 24.1}
  ]
}

print(json.dumps(example, indent=2))

print(json.dumps(example, indent=2, separators=(". ", " = ")))

print(json.dumps(example, indent=2, sort_keys=True))
