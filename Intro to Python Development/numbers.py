# pi = 3.17849
# print(pi)

# first_num = input('Please enter a number')
# second_num = input('Please enter another number')
# print(int(first_num) + int(second_num))
# print(float(first_num) + float(second_num))

# days_in_February = 28
# print(str(days_in_February) + " total days in February")

# days_in_march = 30
# print(str(days_in_march) + " Days in March")

# days_in_November = 30
# print(str(days_in_November) + " total days in November")

# from datetime import datetime
# current_date = datetime.now()
# print('Today is ' + str(current_date))

# from datetime import datetime
# current_date = datetime.now()
# print('Today is ' + str(current_date))

# from datetime import datetime, timedelta
# today = datetime.now()
# print('Today is: ' + str(today))
# one_day = timedelta(days = 1)
# yesterday = today - one_day
# print('Yesterday was: ' + str(yesterday))

# from datetime import datetime, timedelta
# today = datetime.now()
# print('Today is: ' + str(today))

# one_day = timedelta(days=1)
# yesterday = today - one_day
# print('Yesterday was ' + str(yesterday))

# from datetime import datetime
# current_date = datetime.now()
# print('Day: ' + str(current_date.day))
# print('Month: ' + str(current_date.month))
# print('Year: ' + str(current_date.year))

# from datetime import datetime
# current_date = datetime.now()
# print('Day: ' + str(current_date.day))
# print('Month: ' + str(current_date.month))
# print('Year: ' + str(current_date.year))

# from datetime import datetime
# current_date = datetime.now()
# print('Day: ' + str(current_date.day))
# print('Month; ' + str(current_date.month))
# print('Year: ' + str(current_date.year))

# from datetime import datetime
# birthday = input('When is your birthday (dd/mm/yyyy)? ')
# birthday_date = datetime.strptime(birthday, '%d/%m/%Y')
# print('Birthday: ' + str(birthday_date))

# from datetime import datetime
# birthday = input('When is your birthday (dd/mm/yyyy)? ')
# birthday_date = datetime.strptime(birthday, '%d/%m/%Y')
# print('Birthday: ' + str(birthday_date))

# from datetime import datetime, timedelta
# birthday = input("When is your birthday (dd/mm/yyyy)? ")
# birthday_date = datetime.strptime(birthday, '%d/%m/%Y')
# print("Birthday: " + str(birthday_date))
# one_day = timedelta(days = 1)
# birthday_eve = birthday_date - one_day
# print("Day before birthday: " + str(birthday_eve))

from datetime import datetime, timedelta
birthday = input('When is your birthday (dd/mm/yyyy)? ')
birthday_date = datetime.strptime(birthday, '%d/%m/%Y')
print('Birthday: ' + str(birthday_date))
one_day = timedelta(days = 1)
birthday_eve = birthday_date - one_day
print('Day before birthday: ' + str(birthday_eve))