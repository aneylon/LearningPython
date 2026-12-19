print("Dates")

import datetime

date = datetime.datetime.now()

print('Now', date)

print("Year", date.year)

print('?', date.strftime("%A"))

create = datetime.datetime(2020, 4, 23)

print(create)

print(create.strftime('%B'))

