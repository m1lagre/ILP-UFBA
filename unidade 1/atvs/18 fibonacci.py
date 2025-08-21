N = int(input())
i = 0
O, P = 0, 1
total = 0

while i < N:
       final = O + P
       O = P
       P = final
       total += final
       i += 1
       
print (O)
