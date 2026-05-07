# string data types

# literal assignment
first = 'Jim'
last = "Amponsah"

# print(type(first))
# print(type(first) == str)
# print(isinstance(first, str))

#constructor function
# pizza = str("Peproni")
# print(type(pizza))
# print(type(pizza) == str)
# print(isinstance(pizza, str))

# Concatenation
fullname = first + " " + last
print(fullname)

fullname += "!"
print(fullname)

# Casting number to string
decade =str(1980)
print(type(decade))
print(decade)

statement = "I like rock music from " + decade + "s."
print(statement)

# Multiple lines
multilines = '''
Hey, how are you?

I was just checking in.
                           All good?
'''
print(multilines)

# Escaping special character's
sentence = 'I\'m back at work!\tHey!\n\nWhere\'s this at\\located?'
print(sentence)

# String methods

print(first)
print(first.lower())
print(first.upper())

print(multilines.title())
print(multilines.replace('good','ok'))
print(multilines)

print(len(multilines))
multilines += '                                                            '
multilines += '               ' + multilines
print(len(multilines))

print(len(multilines.strip()))
print(len(multilines.lstrip()))
print(len(multilines.rstrip()))

print(" ")

# Build a menu
title = "menu".upper()
print(title.center(20 , "="))
print("Coffee".ljust(16, ".") + "$1".rjust(4))
print("Tea".ljust(16, ".") + "$15".rjust(4))
print("Cocoa".ljust(16, ".") + "$31".rjust(4))
print("Krousier".ljust(16, ".") + "$20".rjust(4))

print(" ")

#Built in functions for numbers
gpa = float(3.89)
print(gpa)
print(abs(gpa))
print(abs(gpa * -1))
print(round(gpa))
print(round(gpa,1))

import math
print(math.pi)
print(math.sqrt(64))
print(math.ceil(gpa))
print(math.floor(gpa))


