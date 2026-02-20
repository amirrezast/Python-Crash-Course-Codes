def calender(date_1, date_2, started_dow, count_dow):
    days = 0
    # date_1 = '1900/1/1'
    # date_2 = '1901/3/18'
    # started_dow = "monday"
    # count_dow = "sunday"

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
    days -= dd_1
    days += dd_2

    now_dow = dow[(now[started_dow] + days) % 7]

    if now[started_dow] <= now[count_dow]:
        count = 1 + (days//7)
    else:
        count = days//7
    print(date_2)

    # print(dow)
    # print(yy_1, mm_1, dd_1)
    # print(yy_2, mm_2, dd_2)
    # print(days, now_dow, count)
        
        
    return now_dow


    # print(yy_1, mm_1, dd_1)
    # print(yy_2, mm_2, dd_2)
    # print(days, now_dow, count)

# y = 2022
# m = 3
# first_om = "tuesday"
# now_dow = calender(f"{y}/{m}/1", f"{y}/{m + 1}/1", first_om, "sunday")
# print(now_dow)
sunday_fom = 0
first_om = "tuesday"
for y in range(1901, 2001):
    for m in range(1, 13):
        if m == 12:
            noww = calender(f"{y}/{m}/1", f"{y + 1}/1/1", first_om, "sunday")
            print(noww)
            if noww == "sunday":
                sunday_fom += 1
            first_om = noww
        else:
            noww = calender(f"{y}/{m}/1", f"{y}/{m + 1}/1", first_om, "sunday")
            print(noww)
            if noww == "sunday":
                sunday_fom += 1
            first_om = noww

print(sunday_fom)

exit(input("Press ENTER to exit"))
