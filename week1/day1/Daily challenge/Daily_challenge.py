#1. Ask for User Input:
User_string=input("Enter a string of exactly 10 characters:")

#2. Check the Length of the String:
if len(User_string) < 10:
    print ("The string is not long enough.")
elif len(User_string) > 10:
    print ("The string is too long.")
else:
    print ("Perfect string!")

#3. Print the First and Last Characters:
print(f"first character:{User_string[0]}")
print(f"first character:{User_string[-1]}")

#4. Build the String Character by Character:
print("\nBilding the string progressively:")
temp_str=""
for char in User_string:
    temp_str+=char
    print(temp_str)

#5. Bonus: Jumble the String (Optional)
import random
print("\nJumbled string:")
char_list = list(User_string)
random.shuffle(char_list)
jumbled_string = ''.join(char_list)
print(jumbled_string)