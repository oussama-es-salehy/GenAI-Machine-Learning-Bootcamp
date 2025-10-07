#ex1
class Pets():
    def __init__(self, animals):
        self.animals = animals

    def walk(self):
        for animal in self.animals:
            print(animal.walk())

class Cat():
    is_lazy = True

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def walk(self):
        return f'{self.name} is just walking around'


class Siamese(Cat):
    pass

class Bengal(Cat):
    def sing(self, sounds):
        return f'{sounds}'

class Chartreux(Cat):
    def sing(self, sounds):
        return f'{sounds}'


bengal_obj=Bengal("mosa",4)
chartreux_obj=Chartreux("sosi",6)
siamese_obj=Siamese("white",5)
all_cats = [bengal_obj, chartreux_obj, siamese_obj]

sara_pets=Pets(all_cats)
sara_pets.walk()


#ex2

class Dog:
    def __init__(self, name, age, weight):
        self.name = name
        self.age = age
        self.weight = weight

    def bark(self):
        return f"{self.name} is barking"

    def run_speed(self):
        return self.weight / self.age * 10

    def fight(self, other_dog):
        my_strength = self.run_speed() * self.weight
        other_strength = other_dog.run_speed() * other_dog.weight
        if my_strength > other_strength:
            return f"{self.name} won the fight against {other_dog.name}"
        elif my_strength < other_strength:
            return f"{other_dog.name} won the fight against {self.name}"
        else:
            return f"The fight between {self.name} and {other_dog.name} is a draw"

dog1 = Dog("Rex", 5, 20)
dog2 = Dog("Buddy", 3, 15)
dog3 = Dog("Rocky", 4, 25)

print(dog1.bark())
print(dog2.run_speed())
print(dog1.fight(dog2))
print(dog3.fight(dog1))


#3
import random
class PetDog(Dog):
    def __init__(self, name, age, weight):
        super().__init__(name, age, weight)
        self.trained = False

    def train(self):
        print(self.bark())
        self.trained = True

    def play(self, *args):
        dogs_names = [self.name] + [dog.name if isinstance(dog, Dog) else str(dog) for dog in args]
        print(f"{', '.join(dogs_names)} all play together")

    def do_a_trick(self):
        if self.trained:
            tricks = ["does a barrel roll", "stands on his back legs", "shakes your hand", "plays dead"]
            print(f"{self.name} {random.choice(tricks)}")

# Test PetDog methods
my_dog = PetDog("Fido", 2, 10)
my_dog.train()
my_dog.play("Buddy", "Max")
my_dog.do_a_trick()


#4

class Person:
    def __init__(self,first_name,age):
        self.first_name=first_name
        self.age=age
        self.last_name=""

    def is_18(self):
        return self.age>18
    
class Family:
    def __init__(self,last_name):
        self.last_name=last_name
        self.members=[]

    def born(self, first_name, age):
        new_member = Person(first_name, age)
        new_member.last_name = self.last_name
        self.members.append(new_member)

    def check_majority(self, first_name):
        person = next((member for member in self.members if member.first_name == first_name), None)
        if person:
            if person.is_18():
                print(f"You are over 18, your parents Jane and John accept that you will go out with your friends")
            else:
                print(f"Sorry, you are not allowed to go out with your friends.")
        else:
            print(f"No member with the name {first_name} found.")

    def family_presentation(self):
        print(f"Family last name: {self.last_name}")
        for member in self.members:
            print(f"{member.first_name}, Age: {member.age}")

my_family = Family("Smith")
my_family.born("Alice", 20)
my_family.born("Bob", 16)
my_family.born("Charlie", 25)

my_family.family_presentation()
my_family.check_majority("Alice")
my_family.check_majority("Bob")
my_family.check_majority("Charlie")
my_family.check_majority("David") 
