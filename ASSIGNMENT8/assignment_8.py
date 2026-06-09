import calendar
year = int(input("Enter year: "))

start_month = input("Enter start month: ")
end_month = input("Enter end month: ")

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

if start_month.isdigit():
    start_month = int(start_month)
else:
    start_month = months[start_month.lower()]

if end_month.isdigit():
    end_month = int(end_month)
else:
    end_month = months[end_month.lower()]

for month in range(start_month, end_month + 1):
    print(calendar.month(year, month))