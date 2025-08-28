# many values to multiple variables
# x, y, z = "Orange", "Banana", "Cherry"
# print(x)
# print(y)
# print(z)

# one value to multiple variables
# x = y = z = "Orange"
# print(x)
# print(y)
# print(z)

# unpack a list
# fruits = ["apple", "banana", "cherry"]
# x, y, z = fruits
# print(x)
# print(y)
# print(z)

# in the print() function, you output multiple variables, separated by a comma:
# x = 'Python'
# y = 'is'
# z = 'awesome'
# print(x, y, z)

# + operator
# x = 'Python ' put a space so the output will be clean
# y = 'is '
# z = 'awesome'
# print(x + y + z)

# we can't combine a string and a number, the result will be error
# x = 6
# y = 'Happy'
# print(x + y)

# x = 6
# y = 'happy'
# print(x, y)

# global variables
# x = 'awesome'


# def myfunc():
#     print('Python is ' + x)


# myfunc() is used to execute the function myfunc

# x = 'awesome'


# def myfunc():
#     x = 'fantastic'
#     print('Python is ' + x)


# myfunc()

# print('Python is ' + x)

# the global keyword
# def myfunc():
#     global x
#     x = 'fantastic'


# myfunc()

# print('Python is ' + x)

# change the value of a global variable inside a function
# x = 'awesome'


# def myfunc():
#     global x
#     x = 'fantastic'


# myfunc()

# print('Python is ' + x)

# data types: complex
# x = 1j
# print(type(x))

# data types: dict
# x = {'name': 'Calista', 'age': '17'}
# print(type(x))

# data types: set
# x = {'apple', 'banana', 'cherry'}
# print(type(x))

# data types: frozenset
# x = frozenset({'apple', 'banana', 'cherry'})
# print(type(x))

# data types: bytes
# x = b'hello'
# print(type(x))

# data types: bytearray
# x = bytearray(5)
# print(type(x))

# data types: memoryview
# x = memoryview(bytes(5))
# print(type(x))

# x = -234566
# print(type(x)) tanda minus jg tetap int

# x = -234e566
# print(type(x)) termasuk float

# random number
# import random

# print(random.randrange(1, 10)) the result will be random but still in scale 1 to 9

# multiline strings
# a = '''Lorem ipsum dolor sit amet,
# consectetur adipiscing elit,
# sed do eiusmod tempor incididunt
# ut labore et dolore magna alliqua.'''
# print(a)

# strings are array
# a = 'Hello, World!'
# print(a[1])

# looping through a string
# for x in "banana":
#     print(x)

# string length --> hitung berapa byk kata
# a = "Hello, World!"
# print(len(a))

# check string
# txt = "The best things in life are free!"
# print("free" in txt) = True

# txt = "The best things in life are free!"
# if "free" in txt:
#     print("Yes, 'free' is present.")

# txt = "The best things in life are free"
# print("expensive" not in txt) = True
