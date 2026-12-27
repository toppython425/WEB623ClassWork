from datetime import datetime, timedelta

# 1. Получение текущей даты и времени
now = datetime.now()
print(now)
print()

# 2. Установка разницы во времени (макс недели)
delta = timedelta(weeks=1, days=5)
print(delta)
past_date = now - delta
print(past_date)
print()

today = datetime.today()
# 3. Форматирование даты и времени
# %Y — год (четырёхзначный);
formatted_date = today.strftime('%d-%m-%Y %H:%M:%S')
print(formatted_date)
# %y — год (двухзначный);
formatted_date = today.strftime('%d-%m-%y %H:%M:%S')
print(formatted_date)
# %m — месяц (двухзначный);
# %B — месяц (название полное);
formatted_date = today.strftime('%d-%B-%Y %H:%M:%S')
print(formatted_date)
# %b — месяц (название сокращенное);
formatted_date = today.strftime('%d-%b-%Y %H:%M:%S')
print(formatted_date)
# %d — день (двухзначный);
# %A - день недели полный;
formatted_date = today.strftime('%A-%m-%Y %H:%M:%S')
print(formatted_date)
# %a - день недели полный сокращенный;
formatted_date = today.strftime('%a-%m-%Y %H:%M:%S')
print(formatted_date)
# %H — час (24-часовой формат);
# %M — минуты;
# %S — секунды.


# 4. Получение даты из текста
some_text = "14>05>2026 20ч.35м.38с."
datetime_obj = datetime.strptime(some_text, '%d>%m>%Y %Hч.%Mм.%Sс.')
print(datetime_obj, type(datetime_obj))
print()

# 5. Вычисление разницы между датами
date1 = datetime(2025, 1, 1)
date2 = datetime(2026, 5, 1)
dates_delta = date2 - date1
print(dates_delta.days)
