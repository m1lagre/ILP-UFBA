Stock = {'HEINEKEN': [5.00 , 10] , 'DEVASSA':[2.00 , 20] , 'ITAIPAVA' : [3.00 , 18]}
Sale = True
total = 0

while Sale is True:
    BeerName = input("what beer you want?\n")
    BeerName = BeerName.upper()
    AmountUWant = int(input("how much beer do you want?\n"))
    Stock[BeerName][1] -= (AmountUWant)
    total += (Stock[BeerName][0]*AmountUWant) 
    More = input('Wanna buy more?\n')
    More = More.upper()
    if More == "YES": Sale = True
    else: Sale = False

print (Stock)
print (f'R${total:.2f}')