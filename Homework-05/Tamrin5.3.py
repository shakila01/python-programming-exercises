from datetime import datetime

alarm_hour = int(input("enter alarm hour: "))
alarm_minute = int(input("enter alarm minute: "))

while True:
    now = datetime.now().time()
    if now.hour == alarm_hour and now.minute == alarm_minute:
        print("wake up!")
        break
    else:
        print(f"{now.hour}:{now.minute}")