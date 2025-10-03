#1
my_fav_numbers={1,3,8,10}
my_fav_numbers.add(2)
my_fav_numbers.add(5)
my_fav_numbers.pop()
print(my_fav_numbers)

friend_fav_numbers={4,7,9} 
print(friend_fav_numbers) 

our_fav_numbers=friend_fav_numbers.union(my_fav_numbers)
print(our_fav_numbers)

#2
tuple=(1,2,3,4)

#A tuple is immutable, meaning its size and contents cannot be changed after it is created. 

#3
basket = ["Banana", "Apples", "Oranges", "Blueberries"]
basket.remove("Banana")
basket.remove("Blueberries")
basket.append("Kiwi")
basket.append("Apples")
print(basket.count("Apples"))
basket.clear()
print(" the final state of the list",basket)

#4
sequence=[i*0.5 for i in range (3,11)]
print (sequence)

#5

for index,i in enumerate (range(1,21)):
    if index%2==0:
        print(i," \n")


#6
my_name="oussama"

while True:
    user_input=input("give me name")
    if user_input==my_name:
        print("That's my name! The episode stopped.")
        break
    else:print("That's not my name. Try again.")

#7

fav_fruits = input("Enter your favorite fruit (space-separated): ")

fav_fruits_list = fav_fruits.split()

shosen_fruit = input("Enter the name of the fruit: ")

if shosen_fruit  in fav_fruits_list:
    print("You've chosen one of your favorite fruits! Enjoy!")
else:
    print("You've chosen a new fruit. I hope you enjoy it!")

#8
"""Enter pizza toppings one by one. Type 'quit' to finish.

Enter a topping: cheese
Adding cheese to your pizza.
Enter a topping: pepperoni
Adding pepperoni to your pizza.
Enter a topping: olives
Adding olives to your pizza.
Enter a topping: quit

Your pizza has the following toppings:
- cheese
- pepperoni
- olives
Total cost of your pizza: $17.50"""

print("Enter pizza toppings one by one. Type 'quit' to finish.")
toppings =[]
base_price =10.0
topping_price=2.5
while(True):
    topping=input("Enter a topping: ")
    if topping!="quit":
        toppings.append("topping")
    else:break
print("Your pizza has the following toppings:")
for topping in toppings:
    print("- ",topping)
totale=base_price+2.5*len(toppings)
print("Total cost of your pizza: ",totale)

#9

print ("Enter the ages of family members. Type Done when finished.\n")
totale_cost=0
while True:
    age_input = input("Enter age: ")
    if age_input.lower() == "done":
       break

    try:
       age = int(age_input)
    except ValueError:
       print("Please enter an integer or Done.")
       continue
    
    if age<3:
        totale_cost+=0
    elif 3<=age<=12:
         totale_cost+=10
    elif age>=15:
         totale_cost+=15

      
print(f"Total ticket cost: ${totale_cost}")



##Bonus
attendees=[]
print("Enter the ages of family members. Type 'Done' when finished.\n")
while True:
    age_input=input("Enter age: ")
    if age_input.lower() == "done":
        break
    try:
        age = int(age_input)
    except ValueError:
        print("Please enter an integer or Done.")
        continue
    attendees.append(age)

    
total_cost = [age for age in attendees if 16 <= age <= 21]
print(f"\nTotal ticket cost: ${total_cost}")


#ex10
sandwich_orders = ["Tuna", "Pastrami", "Avocado", "Pastrami", "Egg", "Chicken", "Pastrami"]
finished_sandwiches=[]
while "Pastrami" in  sandwich_orders:
    sandwich_orders.remove("Pastrami")

while sandwich_orders:
    current_sandwich=sandwich_orders.pop()
    print(f"i made your {current_sandwich} sandwich.")
    finished_sandwiches.append(current_sandwich)

print("\nAll sandwiches finished:")
print(finished_sandwiches)