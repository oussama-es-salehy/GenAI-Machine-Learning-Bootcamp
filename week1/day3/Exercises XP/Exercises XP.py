#1
keys = ['Ten', 'Twenty', 'Thirty']
values = [10, 20, 30]
my_dict = dict(zip(keys, values))
print (my_dict)

#2
#family = {"rick": 43, 'beth': 13, 'morty': 5, 'summer': 8}
family = {}
total_cost = 0


n = int(input("How many family members? "))

for i in range(n):
    name = input(f"Enter name of member {i+1}: ")
    age = int(input(f"Enter age of {name}: "))
    family[name] = age

for name, age in family.items():
    if age < 3:
        price = 0
    elif 3 <= age <= 12:
        price = 10
    else:
        price = 15

    print(f"{name.capitalize()} (age {age}) pays ${price}")
    total_cost += price

print(f"\nTotal cost for the family: ${total_cost}")


#3
brand = {
    "name": "Zara",
    "creation_date": 1975,
    "creator_name": "Amancio Ortega Gaona",
    "type_of_clothes": ["men", "women", "children", "home"],
    "international_competitors": ["Gap", "H&M", "Benetton"],
    "number_stores": 7000,
    "major_color": {
        "France": "blue",
        "Spain": "red",
        "US": ["pink", "green"]
    }
}


brand["number_stores"] = 2

print(f"Zaras clients are: {', '.join(brand['type_of_clothes'])}")

brand["country_creation"] = "Spain"

if "international_competitors" in brand:
    brand["international_competitors"].append("Desigual")

brand.pop("creation_date")
print("Last competitor:", brand["international_competitors"][-1])
print("Major colors in the US:", brand["major_color"]["US"])
print("Number of keys:", len(brand))
print("All keys:", list(brand.keys()))

#bonus
more_on_zara = {
    "creation_date": 1975,
    "number_stores": 10000
}

brand.update(more_on_zara)

print("\nUpdated brand dictionary:")
print(brand)

#4

users = ["Mickey", "Minnie", "Donald", "Ariel", "Pluto"]
dictionary={user :i for i, user in enumerate(users)}
print(dictionary)

dictionary2={i:user for i, user in enumerate(users)}
print(dictionary2)

dictionary3={i:user for i, user in enumerate(sorted(users))}
print(dictionary3)