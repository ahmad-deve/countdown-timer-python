import time
import os
user_timer = int(input("Enter the time: (IN seccond's)"))
for p in range(user_timer,0,-1):
    second = p%60
    mint = int(p/60)%60
    hr = int(p/3600)
    os.system("cls" if os.name == "nt" else "posix")
    print(f"{hr:02} hr:{mint:02} mint:{second:02} sec")
    time.sleep(1)
print("time up!")