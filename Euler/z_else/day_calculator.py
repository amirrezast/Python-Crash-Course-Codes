# YY/MM/DD
# 2000/10/22
# 2000/04/14

# date_1 = input('SATART: ')
# date_2 = input('END: ')
# started_dow = input('Day of the week that date started: ').lower()
# count_dow = input('Day of the week you want to count: ').lower()
days = 0
date_1 = '1900/1/1'
date_2 = '2022/3/20'
started_dow = "monday"
count_dow = "sunday"
sunday_fom = 0

now = {
    "saturday": 0,
    "sunday": 1,
    "monday": 2,
    "tuesday": 3,
    "wednesday": 4,
    "thursday": 5,
    "friday": 6,
}
dow = {}
for day, number in now.items():
    dow[number] = day
print(dow)

start = date_1.split("/")
end = date_2.split("/")

yy_1 = int(start[0])
mm_1 = int(start[1])
dd_1 = int(start[2])

yy_2 = int(end[0])
mm_2 = int(end[1])
dd_2 = int(end[2])

for year in range(yy_1 + 1, yy_2):
    if year % 100 == 0:
        if year % 400 == 0:
            days += 1
        days += 365
    elif year % 4 == 0:
        days += 366
    else:
        days += 365

if yy_1 == yy_2:
    for month in range(mm_1, mm_2):
        if month == 2:
            if yy_1 % 100 == 0:
                if yy_1 % 400 == 0:
                    days += 1
                days += 28
            elif yy_1 % 4 == 0:
                days += 29
            else:
                days += 28
        elif month in [4, 6, 9, 11]:
            days += 30
        else:
            days += 31
        print(days)
else:
    for month in range(mm_1, 13):
        if month == 2:
            if yy_1 % 100 == 0:
                if yy_1 % 400 == 0:
                    days += 1
                days += 28
            elif yy_1 % 4 == 0:
                days += 29
            else:
                days += 28
        elif month in [4, 6, 9, 11]:
            days += 30
        else:
            days += 31
        print(days)

    for month in range(1, mm_2):
        if month == 2:
            if yy_2 % 100 == 0:
                if yy_2 % 400 == 0:
                    days += 1
                days += 28
            elif yy_2 % 4 == 0:
                days += 29
            else:
                days += 28
        elif month in [4, 6, 9, 11]:
            days += 30
        else:
            days += 31
        print(days)
days -= dd_1
days += dd_2
print(days)

now_dow = dow[(now[started_dow] + days) % 7]

if now[started_dow] <= now[count_dow]:
    count = 1 + (days//7)
else:
    count = days//7

print(dow)
print(yy_1, mm_1, dd_1)
print(yy_2, mm_2, dd_2)
print(days, now_dow, count)

exit(input("Press ENTER to exit"))