# Password generator
import random
import string

def password():
    letters = string.ascii_letters
    nums = string.digits
    punt = string.punctuation
    options = letters + nums + punt
    my_password = ""
    for n in range (0, len_pass):
         my_password += random.choice(options)
    return my_password

len_pass = int(input("Please insert here the length of your password\n"))

print (f"There's your password: {password()}")





