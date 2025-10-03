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
i=1
for i in range(y+1):
    array.append(i*x)
print (array)

#2
"""Example 2:

Input:
users word: "wiiiinnnnd"
Output:wind"""

users_word=input("users_word:")
new_char=""
for character in users_word:
    if character not in new_char:
        new_char+=character
print("the neew character :",new_char)
