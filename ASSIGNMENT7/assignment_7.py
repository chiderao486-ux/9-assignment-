import calendar

year = int(input("enter year:"))
month = input("enter month number/name:")
months = {
    "january": 1,
    "february": 2,
    "march": 3,
    "april": 4,
    "may": 5,
    "june": 6,
    "july": 7,
    "august": 8,
    "september": 9,
    "october": 10,
    "november": 11,
    "december": 12  
}
if month.isdigit():
    month = int(month)
else:
    month = months[month.lower()]
print(calendar.month(year,month))