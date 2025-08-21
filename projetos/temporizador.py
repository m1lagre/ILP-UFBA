# How to make a cronometer
import time

t = int(input("Insert the seconds amount: "))
while t != 0:
    minutes, seconds = divmod(t, 60)
    timer = (f"{minutes}:{seconds}")
    print (timer, end='\r')
    time.sleep(1)
    t -= 1

print ("time's finised")



#else: print ("We just accept numbers, genious.")


