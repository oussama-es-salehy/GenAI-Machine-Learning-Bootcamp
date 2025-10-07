# Exercise 1, 2, 3
birthdays = {
    "Oussama": "2001/05/12",
    "Sara": "1999/03/21",
    "Youssef": "2000/11/02",
    "Imane": "2002/07/15",
    "Amine": "1998/09/30"
}

print("Welcome! You can look up the birthdays of the people in the list!")
print("\nHere are the people in the list:")
for name in birthdays:
    print("-", name)

new_name = input("\nEnter a new person's name to add: ")
new_birthday = input("Enter their birthday (YYYY/MM/DD): ")
birthdays[new_name] = new_birthday

name = input("\nEnter a name to look up their birthday: ")

if name in birthdays:
    print(f"{name}'s birthday is {birthdays[name]}")
else:
    print(f"Sorry, we don’t have the birthday information for {name}")

# Exercise 4
items = {
    "banana": 4,
    "apple": 2,
    "orange": 1.5,
    "pear": 3
}
for item, price in items.items():
    print(f"The {item} costs {price} per unit.")

items = {
    "banana": {"price": 4, "stock": 10},
    "apple": {"price": 2, "stock": 5},
    "orange": {"price": 1.5, "stock": 24},
    "pear": {"price": 3, "stock": 1}
}
total_cost = 0
for item in items:
    total_cost += items[item]["price"] * items[item]["stock"]
print(f"\nThe total cost to buy everything in stock is {total_cost}")
