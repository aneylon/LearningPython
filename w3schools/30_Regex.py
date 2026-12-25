print("Regex")

import re

text = "The rain in Spain"

res = re.search("^The.*Spain$", text)

print(res)

# Functions
# re.findall()
# re.search()
# re.split()
# re.sub()

all = re.findall('ai', text)
portugal = 'Portugal'
all_two = re.findall(portugal, text)
print(all)
print(all_two)

search = re.search(" ", text)
search_two = re.search(' ', portugal)
print(search)
print(search_two)

split = re.split(" ", text)
split_first = re.split(" ", text, maxsplit=1)
split_two = re.split(" ", portugal)
print(split)
print(split_first)
print(split_two)

sub = re.sub(" ", '9', text)

print(sub)

print("Match")

print(res.span())
print(res.string)
print(res.group())