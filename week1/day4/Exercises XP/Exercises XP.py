#ex1
def display_message():
    print("I am learning about functions in Python.")
display_message()


#ex2
def favorite_book(title):
    print(f"One of my favorite books is {title}.")
favorite_book("Alice in Wonderland")

#ex3
def describe_city(city, country="Unknown"):
    print(f"{city} is in {country}.")
describe_city("Reykjavik", "Iceland")
describe_city("Paris")


#ex4
import random
def guess_number(user_number):
    random_number = random.randint(1, 100)
    if user_number == random_number:
        print("Success!")
    else:
        print(f"Fail! Your number: {user_number}, Random number: {random_number}")

guess_number(50)


#ex5
def make_shirt(size="large", text="I love Python"):
    print(f"The size of the shirt is {size} and the text is '{text}'.")

make_shirt()
make_shirt("medium")
make_shirt("small", "Custom message")
make_shirt(size="extra large", text="Code is life!")


#ex6
magician_names = ["Harry Houdini", "David Blaine", "Criss Angel"]
def show_magicians(names):
    for magician in names:
        print(magician)
def make_great(names):
    for i in range(len(names)):
        names[i] = names[i] + " the Great"

make_great(magician_names)
show_magicians(magician_names)


#ex7
def get_random_temp():
    return random.uniform(-10, 40)
def main():
    temp = get_random_temp()
    print(f"The temperature right now is {temp:.1f} degrees Celsius.")
    if temp < 0:
        print("Brrr, that`s freezing! Wear some extra layers today.")
    elif 0 <= temp < 16:
        print("Quite chilly! Don`t forget your coat.")
    elif 16 <= temp < 23:
        print("Nice weather.")
    elif 24 <= temp < 32:
        print("A bit warm, stay hydrated.")
    else:
        print("It`s really hot! Stay cool.")

main()
