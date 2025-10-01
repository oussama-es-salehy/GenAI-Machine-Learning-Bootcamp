#ex1
print("Hello world\n"*4)

#########################################
#ex2
print("(99^3)*8=",(99**3)*8)

######################################
#ex3
False
True
False
TypeError
False

#####################################
#ex4

computer_brand="hp"
print(f"I have a <{computer_brand}> computer.")

#####################################
#ex5

shoe_size=43
age=22
name="oussama"
info1=f"my name is {name},i am {age} years old , and my shoe size is {shoe_size}."
print(info1)

#####################################
#ex6
a=10
b=6
if a>b:
    print("hello world")

#####################################
#ex7

x=int(input("give me number"))
if x%2==0:
    print("this number is even")
else:print("this number is odd")

#####################################
#ex8
name ="oussama"

user_name=input("What is your name?")

if name==user_name.lower():
    print(f"Wow! We have the same name, {user_name}!")
else :print(f"Nice to meet you, {user_name}!")

#####################################
#ex9
height=float(input("Enter your height in cm:"))
if height>145:
    print("You're tall enough to ride a horse!")
else :print("Excuse me, you need to grow a little before you can ride a horse.1")