def TotalPrice(valor, unit, discount):
    total = valor*unit
    if discount == "Yes":
        total *= 0.9
    return total



valor = int(input("How much does the product cost?\n"))
unit = int(input("How many units of the product?\n"))
discount = input("Is the product on a discount?\n")
print (f"{TotalPrice(valor, unit, discount)} dollars")
