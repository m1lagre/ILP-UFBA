def Bigger(list):
    if not list:
        return None
    else: 
        max = list[0]
        for i in list:  #   for i in range ((len(list)+1)):
            if i > max:
             max = i
        return max


info = list(map(int, input().split()))

print (Bigger(info))