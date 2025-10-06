#Exercise 1: Cats
class Cat:
    def __init__(self, cat_name, cat_age):
        self.name = cat_name
        self.age = cat_age

# Step 1: Create cat objects
cat1 = Cat("sozi",3)
cat2 = Cat("black",2)
cat3 = Cat("white",6)

# Step 2: Create a function to find the oldest cat
def find_oldest_cat(cat1, cat2, cat3):
     return max([cat1,cat2,cat3],key= lambda cat:cat.age)

# Step 3: Print the oldest cat's details
oldest_cat=find_oldest_cat(cat1, cat2, cat3)
print(f"The oldest cat is {oldest_cat.name}, and is {oldest_cat.age} years old.")


#Exercise 2: dogs
class Dog():
    def __init__(self, name_of_the_dog,height_of_dog):
        print("A new dog has been initialized !")
        print("His name is", name_of_the_dog)
        self.name = name_of_the_dog
        self.height=height_of_dog
    """Create a bark() method that prints “ goes woof!”.
    Create a jump() method that prints “ jumps cm high!”, where x is height * 2."""
    def bark(self):
        print(f"{self.name} goes woof!")
    def jump(self):
        jump_height = self.height * 2
        print(f"{self.name} jumps {jump_height} cm high!")


davids_dog = Dog('davids',19)
sarahs_dog = Dog("sarahs",26)


print(f"{davids_dog.name} is {davids_dog.height} cm tall.")
davids_dog.bark()
davids_dog.jump()

print(f"{sarahs_dog.name} is {sarahs_dog.height} cm tall.")
sarahs_dog.bark()
sarahs_dog.jump()

if davids_dog.height > sarahs_dog.height:
    print(f"{davids_dog.name} is taller than {sarahs_dog.name}.")
elif davids_dog.height < sarahs_dog.height:
    print(f"{sarahs_dog.name} is taller than {davids_dog.name}.")
else:
    print(f"{davids_dog.name} and {sarahs_dog.name} are the same height.")

#Exercise 3 : Who’s the song producer?

class Song:
    def __init__(self ,lyrics):
        self.lyrics=lyrics
    
    def sing_me_a_song(self):
        for line in self.lyrics:
            print(line)


stairway = Song(["There's a lady who's sure",
                  "all that glitters is gold", 
                  "and she's buying a stairway to heaven"])
stairway.sing_me_a_song()
            