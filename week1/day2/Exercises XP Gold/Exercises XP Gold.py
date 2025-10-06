import random

# Exercise 1
list1 = [1, 2, 3]
list2 = [4, 5, 6]
for i in list2:
    list1.append(i)
print(list1)

# Exercise 2
for i in range(1500, 2501):
    if i % 5 == 0 and i % 7 == 0:
        print(i)

# Exercise 3
names = ['Samus', 'Cortana', 'V', 'Link', 'Mario', 'Cortana', 'Samus']
user_name = input("Enter your name: ")
if user_name in names:
    print(names.index(user_name))
else:
    print("Name not found")

# Exercise 4
a = int(input("Input the 1st number: "))
b = int(input("Input the 2nd number: "))
c = int(input("Input the 3rd number: "))
print("The greatest number is:", max(a, b, c))

# Exercise 5
alphabet = "abcdefghijklmnopqrstuvwxyz"
for letter in alphabet:
    if letter in "aeiou":
        print(letter, "is a vowel")
    else:
        print(letter, "is a consonant")

# Exercise 6
words = []
for i in range(7):
    words.append(input(f"Enter word {i+1}: "))
letter = input("Enter a single character: ")
for word in words:
    if letter in word:
        print(f"{letter} found in {word} at index {word.index(letter)}")
    else:
        print(f"{letter} not found in {word}")

# Exercise 7
numbers = list(range(1, 1000001))
print(min(numbers))
print(max(numbers))
print(sum(numbers))

# Exercise 8
values = input("Enter comma-separated numbers: ").split(',')
print(values)
print(tuple(values))

# Exercise 9
wins = 0
losses = 0
while True:
    user_num = input("Enter a number between 1 and 9 (or 'q' to quit): ")
    if user_num.lower() == 'q':
        break
    user_num = int(user_num)
    rand_num = random.randint(1, 9)
    if user_num == rand_num:
        print("Winner!")
        wins += 1
    else:
        print("Better luck next time. The number was", rand_num)
        losses += 1
print("Games won:", wins)
print("Games lost:", losses)
