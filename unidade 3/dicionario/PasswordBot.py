def LoginPassword():
    global id
    LP = (f"That's your login: {users[id]['login']}\nand password: {users[id]['password']}")
    return LP

users = {111: {'Name':'Gabriel', 'password':'123456g', 'login':'gabruxo'}, 222 : {'Name':'Gabryelle', 'password':'654321g','login':'gaberele'}, 
         333 : {'Name':'ben', 'password':'654321g','login':''}}

id = int(input("insert your id\n"))

if id in users:
    login = input ('tell your login\n')
    if login == users[id]['login']: print (f"your password is: {users[id]['password']}")
    elif users[id]['login'] == '': users[id]['login'] = login ; LoginPassword()
    else: print (f"That's your login: {users[id]['login']}\nand password: {users[id]['password']}")
else: print ("We can't find your ID in our list (erro 404)")
