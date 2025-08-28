# list_a = [3, 10, 11, 100, 9]
# print(list_a[2])

# list_a = [3, 10, 11, 100, 9]
# print(list_a[:3])

# list_a = [3, 10, 11, 100, 9]
# print(list_a[::2]) #yg ke 3 itu stepnya

# list_a = [3, 10, 11, 100, 9]
# list_a.append(90)
# print(list_a)

# gravity = (0, 0, -9.8)

# f = {
#     'a': 10,
#     'b': 100,
#     'c': 1000,
# }
# f['c'] = 0
# f['d'] = 98
# print(f)

# set_a = {1, 10, 11, 7, 10} #10 munculnya satu kali doang even dia ada dua
# set_a.add(90)
# print(set_a)

# set_a = {1, 10, 11, 7, 10}
# set_a.remove(10)
# print(set_a)

# set_a = {'apple', 'banana', 'orange'}
# set_a.add('apple')
# print(set_a)

# def volume_cylinder(radius, height=3):
#     volume = 3.14 * radius ** 2 * height
#     return volume

# volume_1 = volume_cylinder(10)
# print(volume_1)

# a = ''.join(['a', 'l',])

def hangman(word, life=5):
    progress = ['_'] * len(word)

    while life > 0 and progress != list(word):
        print(''.join(progress))
        guess = input('your guess:')

        guess = guess.lower()

        # condition if correct
        if guess in word:
            for i, letter in enumerate(word):
                if guess == letter:
                    progress[i] = guess
        else:
            life -= 1
            print('wrong, you have', life, 'life left')

    if progress == list(word):
        print('yeayyy you did it!!!')
    else:
        print('you failed')

    return


hangman(word='python', life=4)

# guess = input('input your name: ')
# print(guess)
