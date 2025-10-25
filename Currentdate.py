from datetime import date, time, datetime

#calliing the today
#function of date class
today=date.today()
now=datetime.now()
print("Today's date is", today)
print("\nCurrent Date and time is", now)

#Printing date's components
print("\nDate components", today.year, today.month, today.day)#use existing variable to extract other information about date
