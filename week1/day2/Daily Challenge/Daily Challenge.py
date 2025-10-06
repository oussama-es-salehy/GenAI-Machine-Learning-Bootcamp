#1
"""Example 1:

Input:

number: 7
length: 5
Output:

[7, 14, 21, 28, 35]""" 
x=int(input("A number:"))
y=int(input("A length:"))
array=[]
for i in range(1,y+1):
    array.append(i*x)
print (array)

#2
"""Example 2:

Input:
users word: "wiiiinnnnd"
Output:wind"""

users_word = input("users_word:")
new_char = ""
prev = None
for ch in users_word:
    if ch != prev:
        new_char += ch
    prev = ch
print(new_char)
print("the neew character :",new_char)
