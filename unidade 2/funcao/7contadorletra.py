def QtfStr(sentence):
    alphabet = "A B C D E F G H I J K L M N O P Q R S T U V W X Y Z"
    count = 0
    for char in sentence:
        if char in alphabet: count+=1
    return count

sentence = input()
print (QtfStr(sentence))