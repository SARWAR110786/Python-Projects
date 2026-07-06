import time

# second = int(time.strftime("%H %M %S"))
# print(check_time)
current_time = time.localtime()
print(current_time)
hour = int(time.strftime("%I", current_time))
minut = int(time.strftime("%M", current_time))
am_pm = time.strftime("%p", current_time)
if (hour<=12 and am_pm == "AM"):
    print("Good! Morning Buddie...")
elif (hour>=1 and hour<6 and am_pm == "PM"):
    print("Good After Noon Budide...!")
elif(hour>=6 and hour<9 and am_pm == "PM"):
    print("Good Evening Buddie!!")
elif(hour>=9 and   hour<12 and am_pm == "PM"):
    print("Good Night Buddie!!")
else:
    print("Something Wrong in Time Function Please Solve it...")