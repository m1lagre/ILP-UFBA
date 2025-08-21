from functionsdata import *

print ("#############################")
print ("What is the expiration date?")
print ("#############################")

due_date = input()

if len(due_date) == 10:
    print (verify_due(due_date))
else: print ("Invalid input")