from datetime import datetime

now = datetime.now()
print(now, type(now))

print(now.year)
print(now.month)
print(now.day)
print(now.hour)
print(now.minute)
print(now.second)

custom_datetime = datetime(year=2026, month=5, day=14, hour=15, minute=32, second=25)
print(custom_datetime)