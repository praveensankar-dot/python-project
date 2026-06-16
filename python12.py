#alarm clock
import time
from datetime import datetime
import winsound
print("*************************************")
print("Welcome to the Alarm Clock!")
alarm_time = input("Enter alarm time (HH:MM:SS): ")
print("Alarm set for:",alarm_time)
print("*************************************")
while True:
    current_time = datetime.now().strftime("%H:%M:%S")
    print("Current time:", current_time, end="\r")
    if current_time == alarm_time:
        winsound.Beep(1000, 3000)
        print("Alarm! pls wake up!")
        break

    time.sleep(1)
    