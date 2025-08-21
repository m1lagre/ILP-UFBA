print ("Welcome to Milagre's Quiz")
answer_user = input("Do you wanna start? (S/N) ")

if answer_user == "N":
    quit() # quit != break

print ("Starting...")

COLOR = input("Whats Gabriel's favorite color?")

if COLOR == "black": print ("Correct!")
else: print ("Wrong answer")
