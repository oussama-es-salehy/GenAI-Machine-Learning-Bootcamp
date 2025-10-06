class Farm:
    def __init__(self, farm_name):
        # ... code to initialize name and animals attributes ...
        self.name = farm_name
        self.animals = {}

    def add_animal(self, animal_type, count=1):
        # ... code to add or update animal count in animals dictionary ...
        if animal_type in self.animals:
            self.animals[animal_type] += count
        else:
            self.animals[animal_type] = count

    def get_info(self):
        # ... code to format animal info from animals dictionary ...
        info = f"{self.name}'s farm\n"
        for animal, count in self.animals.items():
            info += f"{animal} : {count}\n"
        info += "\n    E-I-E-I-0!"
        return info

    def get_animal_types(self):
        return sorted(self.animals.keys())
    
    def get_short_info(self):
        animal_types = self.get_animal_types()
        formatted_animals = []

        for animal in animal_types:
            if self.animals[animal] > 1:
                formatted_animals.append(animal + "s")
            else:
                formatted_animals.append(animal)

        if len(formatted_animals) > 1:
            animals_str = ", ".join(formatted_animals[:-1]) + " and " + formatted_animals[-1]
        else:
            animals_str = formatted_animals[0]

        return f"{self.name}'s farm has {animals_str}."
    
# Test the code 
macdonald = Farm("McDonald")
macdonald.add_animal('cow', 5)
macdonald.add_animal('sheep')
macdonald.add_animal('sheep')
macdonald.add_animal('goat', 12)
macdonald.add_animal('duck')
print(macdonald.get_info())
print(macdonald.get_animal_types())
print(macdonald.get_short_info())

#output:
# McDonald's farm

# cow : 5
# sheep : 2
# goat : 12

#     E-I-E-I-0!