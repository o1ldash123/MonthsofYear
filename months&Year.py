import calendar
count = 0
def dsplayMonthsOfYear(month):
    print("The month is:", calendar.month(0 ,month))
    

for m in range(1, 13):
    count += 1
    dsplayMonthsOfYear(count)
    