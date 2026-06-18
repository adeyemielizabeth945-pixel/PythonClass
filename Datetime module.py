import datetime
# now = datetime.datetime.now()
# print("Current Date and Time:",now)

# today = datetime.date.today()
# print("Today's date:",today)

# current_time = datetime.datetime.now().time()
# print("current_time:",current_time)

# my_birthday = datetime.date(2008,11,22)
# print("my_birthday:",my_birthday)

# now = datetime.datetime.now()
# formatted = now.strftime("%A, %d %B %Y")
# print("Formatted Date:",formatted)

today = datetime.date.today()
future =  today + datetime.timedelta(days=10)
past = today - datetime.timedelta(days=5)

print("10 days from now:",future)
print("5 days ago:",past)