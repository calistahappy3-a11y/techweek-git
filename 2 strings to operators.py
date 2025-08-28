# slicing
# b = "Hello, World!"
# print(b[2:5]) --> sampai 4

# negative indexing
# b = "Hello, World!"
# print(b[-5:-2]) = orl

# remove whitespace
# a = " Hello, World! "
# print(a.strip())

# replace string
# a = "Hello, World!"
# print(a.replace("l", "p"))

# split string becomes the list items
# a = "Hello, World!"
# print(a.split(","))

# string concatenation --> to concatenate, or combine, two strings use the + operator
# a = "Hello"
# b = "World"
# c = a + b
# print(a + " " + b)

# F-strings
# age = 36
# txt = f"My name is John, I am {age}"
# print(txt)

# placeholders and modifiers
# price = 59
# txt = f"The price is {price} dollars"
# print(txt)

# price = 59
# txt = f"The price is {price:.2f} dollars" --> 2f means fixed point number with 2 decimals
# print(txt) = The price is 59.00 dollars

# txt = f"The price is {20 * 59} dollars"
# print(txt)

# escape character --> to insert characters that are illegal in a string
# txt = "We are the so-called \"Vikings\" from the north."
# print(txt)

# boolean values
# print(10 > 9)
# print(10 == 9) False
# print(10 < 9)

# a = 200
# b = 33
# if b > a:
#     print("b is greater than a")
# else:
#     print("b is not greater than a")

# print(bool("Hello")) True
# print(bool(15)) True

# class myclass():
#     def __len__(self):
#         return 0


# myobj = myclass()
# print(bool(myobj)) = False

# functions can return a boolean
# def myFunction():
#     return True


# print(myFunction()) --> myFunction() is defined to return True so print(myFunction()) prints True

# def myFunction():
#     return True


# if myFunction():
#     print("YES!")
# else:
#     print("NO!")

# built-in functions that return a boolean value
# x = 200
# print(isinstance(x, int))

# python identity operators
# x = 5
# print(not (x > 3 and x < 10))
# returns False because not is used to reverse the result

# python membership operators
# x = ["apple", "banana"]
# y = ["apple", "banana"]
# z = x

# print(x is z)
# returns True because z is the same object as x

# print(x is y)
# returns False because x is not the same object as y, even if they have the same content

# print(x == y)
# to demonstrate the difference between "is" and "==": this comparison returns True because x is equal to y

# print(x is not z)
# False

# print(x is not y)
# True

# print(x != y)
# to demonstrate the difference between "is not" and "!=": this comparison returns False because x is equal to y

# operator precedence
# print((6+3) - (6+3))
# print(100 + 5 * 3)
