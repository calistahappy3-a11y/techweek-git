# list items are ordered, changeable, and allow duplicate values.
# ordered means the items have a defined order and that order will not change.
# changeable means we can change, add, and remove items in a list after it has been created
# allow duplicates, lists can have items with the same value
# thislist = ["apple", "banana", "cherry", "banana"]
# print(thislist)

# list length --> to determine how many items a list has
# thislist = ["apple", "banana", "cherry"]
# print(len(thislist)) = 3

# list items - data types
# list1 = ["apple", "banana", "cherry"]
# list2 = [1, 5, 7, 9, 3]
# list3 = [True, False, False]
# print(list1)

# list1 = ["abc", 34, True, 40, "male"]
# print(list1)

# mylist = ["apple", "banana", "cherry"]
# print(type(mylist))

# the list() constructor
# thislist = list(("apple", "banana", "cherry"))
# print(thislist)

# access items
# thislist = ["apple", "banana", "cherry"]
# print(thislist[1])

# range of indexes
# thislist = ["apple", "banana", "cherry", "orange", "kiwi", "melon", "mango"]
# print(thislist[2:5])

# check if item exists
# thislist = ["apple", "banana", "cherry"]
# if "apple" in thislist:
#     print("Yes, apple is in the fruit list")

# change item value
# thislist = ["apple", "banana", "cherry"]
# thislist[1] = "blackcurrant"
# print(thislist)

# thislist = ["apple", "banana", "cherry"]
# thislist[1:2] = ["blackcurrant", "watermelon"]
# print(thislist) = ["apple", "blackcurrant", "watermelon", "cherry"]

# thislist = ["apple", "banana", "cherry"]
# thislist[1:3] = ["watermelon"]
# print(thislist) = ["apple", "watermelon"]

# insert items
# thislist = ["apple", "banana", "cherry"]
# thislist.insert(2, "watermelon")
# print(thislist) = ["apple", "banana", "watermelon", "cherry"]

# append items --> to add an item to the end of the list
# thislist = ["apple", "banana", "cherry"]
# thislist.append("orange")
# print(thislist)

# insert items --> to insert a list item at a specified index
# thislist = ["apple", "banana", "cherry"]
# thislist.insert(1, "orange")
# print(thislist)

# extend list --> to append elements from from another list to the currect list
# thislist = ["apple", "banana", "cherry"]
# tropical = ["mango", "pineapple", "papaya"]
# thislist.extend(tropical)
# print(thislist)

# add any iterable
# thislist = ["apple", "banana", "cherry"]
# thistuple = ("kiwi", "orange")
# thislist.extend(thistuple)
# print(thislist)

# remove specified item
# thislist = ["apple", "banana", "cherry"]
# thislist.remove("banana")
# print(thislist)

# thislist = ["apple", "banana", "cherry", "banana", "kiwi"]
# thislist.remove("banana")
# print(thislist)

# remove specified index --> the pop() method removes the specified index
# thislist = ["apple", "banana", "cherry"]
# thislist.pop(1)
# print(thislist)

# thislist = ["apple", "banana", "cherry"]
# thislist.pop()
# print(thislist) --> ["apple", "banana"]

# thislist = ["apple", "banana", "cherry"]
# del thislist[0] --> the other way to remove the item
# print(thislist)

# thislist = ["apple", "banana", "cherry"]
# del thislist

# clear the list
# thislist = ["apple", "banana", "cherry"]
# thislist.clear()
# print(thislist)

# loop through a list: using a for loop
# thislist = ["apple", "banana", "cherry"]
# for x in thislist:
#     print(x)

# loop through the index numbers
# thislist = ["apple", "banana", "cherry"]
# for i in range(len(thislist)):
#     print(thislist[i])

# while loop
# thislist = ["apple", "banana", "cherry"]
# i = 0
# while i < len(thislist):
#     print(thislist[i])
#     i = i + 1

# looping using list comprehension --> offer shorter syntax for looping
# thislist = ["apple", "banana", "cherry"]
# [print(x) for x in thislist]

# list comprehension
# fruits = ["apple", "banana", "cherry", "kiwi", "mango"]
# newlist = []

# for x in fruits:
#     if "a" in x:
#         newlist.append(x)

# print(newlist) = ["apple", "banana", "mango"]

# one line of code:
# fruits = ['apple', 'banana', 'cherry', 'kiwi', 'mango']

# newlist = [x for x in fruits if 'a' in x]

# print(newlist)

# fruits = ['apple', 'banana', 'cherry', 'kiwi', 'mango']

# newlist = [x for x in fruits if x != 'apple'] only accept items that are not "apple"

# print(newlist)

# iterable
# newlist = [x for x in range(10)]
# print(newlist) = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

# newlist = [x for x in range(10) if x < 5]
# print(newlist)

# fruits = ['apple', 'banana', 'cherry', 'kiwi', 'mango']
# newlist = [x.upper() for x in fruits]
# print(newlist)

# fruits = ['apple', 'banana', 'cherry', 'kiwi', 'mango']
# newlist = [x if x != 'banana' else 'orange' for x in fruits]
# print(newlist) = ['apple', 'orange', ..]
