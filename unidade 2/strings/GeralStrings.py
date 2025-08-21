# Special character " \ "

print ("I don\'t")

print ("Hello \
World")

print ("Hi\nbro")

print ("See\tyou")

# Sum of strings

x = "Hi" ; y = ', how are you?'
print (x+y)

# Turn strings upper or lower

print (x.upper()+y.upper())
print (x.lower()+y.lower())

# Use ord to turn char to numeric ; Use chr to turn numeric to char

print (ord("A"), chr(3))

# Access to one string character specifically

sentence = "WHATSSUP"
print (sentence[6]) 
print (sentence[1:6])
print (sentence[::-1])

# Amount of string letters

print (len(sentence))

# Run through all string letters

for char in sentence:
    print (char)

# Transform string into list / contrarwise

print (list(sentence)) ; print ("".join(sentence))

# Replace

sentence2 = sentence.replace("WHATSSUP", "HEY BROO")
print (sentence2)