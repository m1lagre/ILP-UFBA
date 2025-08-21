# Weight that i want to reach

Wa = int(input("Current Weight\n"))
W = 60

def left():
	global W, Wa, Wleft
	Wleft = (Wa - W)

left ()
print (f"You still have {Wleft} kilos to lose!")
