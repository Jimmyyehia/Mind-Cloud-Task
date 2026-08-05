import time
minutes = int(input("Enter test minutes: "))
seconds = int(input("Enter test seconds: "))
total_seconds = (minutes * 60) + seconds
if total_seconds <= 0 or seconds > 59:
    print("Invalid test duration.")
    exit()
if total_seconds > 300:
    print("Safety limit exceeded! Test duration capped to 05:00.")
    total_seconds = 300
while total_seconds >= 0:
    mins = total_seconds // 60
    secs = total_seconds % 60
    mm = str(mins)
    ss = str(secs)
    if len(mm) == 1:
        mm = "0" + mm
    if len(ss) == 1:
        ss = "0" + ss
    if total_seconds > 30:
        print("POWER ON | Remaining: " + mm + ":" + ss, end="\r")
    elif total_seconds > 10:
        print("STABILIZING SYSTEM | Remaining: " + mm + ":" + ss, end="\r")
    else:
        print("COOLDOWN PHASE | Do not touch | " + mm + ":" + ss, end="\r")
    if total_seconds == 0:
        break
    time.sleep(1)
    total_seconds -= 1
print("\nPower test completed successfully.")
