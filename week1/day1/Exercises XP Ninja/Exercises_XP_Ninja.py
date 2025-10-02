#1:
#The python3 or python command opens the Python interactive console.
#You don't need to be in the Python installation directory, because the system uses the PATH environment variable.
#PATH is the list of directories that the terminal searches for when you type a command.
#Because the Python installation directory is included in PATH, you can run Python3 from anywhere.

#2:
#An alias is a shortcut that lets you replace a long or common command with a shorter one.
#For example, instead of typing python3 every time, you can create an alias so that typing py opens the Python console.
#exp: alias py="python3"

#3
True
True
False
False
True
False

#x is True
#y is False
#a: 5
#b: 10

#4

my_text = """Lorem ipsum dolor sit amet, consectetur adipiscing elit, 
           sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. 
           Ut enim ad minim veniam, quis nostrud exercitation ullamco 
           laboris nisi ut aliquip ex ea commodo consequat. 
           Duis aute irure dolor in reprehenderit in voluptate velit 
           esse cillum dolore eu fugiat nulla pariatur. 
           Excepteur sint occaecat cupidatat non proident, 
           sunt in culpa qui officia deserunt mollit anim id est laborum."""

print(len(my_text))





#5
Longest_sentence = ""
while True:
   user_input=input("Your sentence: ")
   if len(user_input)>len(Longest_sentence) :
     if 'A' not in user_input:
        Longest_sentence=user_input
        print("Congratulations! That's your longest valid sentence.")
     else :print("Incorrect! Your sentence contains the letter A. Try again.")
   else:print("Valid sentence, but not longer than your best.")