# Exercise 1:

#What is a class?
""" A class is a blueprint or template for creating objects.
It defines attributes (data) and methods (functions) that its objects will have."""



#What is an instance?
"""An instance (or object) is a specific realization of a class — created from the class blueprint.
Each instance has its own data stored in its attributes."""



#What is encapsulation?
"""Encapsulation means bundling data (attributes) and methods that operate on that data into one unit (class),
and restricting direct access to some of the object's components.
It protects the internal state of the object."""


#What is abstraction?
"""Abstraction means hiding complex implementation details and showing only the essential features of an object.
It helps reduce complexity and increase readability."""

#What is inheritance?
"""Inheritance allows a class (child/subclass) to acquire attributes and methods from another class (parent/superclass).
It promotes code reuse and hierarchy."""

#What is multiple inheritance?
"""Multiple inheritance is when a class inherits from more than one parent class.
The child class gains attributes and methods from all parent classes."""


#What is polymorphism?
"""Polymorphism means "many forms". It allows different classes to define methods with the same name,
but different behaviors depending on the object type."""


#What is Method Resolution Order (MRO)?
"""MRO defines the order in which Python looks for methods and attributes in a hierarchy of classes.
It ensures consistency when multiple inheritance is involved."""



#ex2:

import random

class Card:
    def __init__(self, suit, value):
        self.suit = suit
        self.value = value

    def __repr__(self):
        return f"{self.value} of {self.suit}"


class Deck:
    def __init__(self):
        self.suits = ["Hearts", "Diamonds", "Clubs", "Spades"]
        self.values = ["A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K"]
        self.cards = [Card(s, v) for s in self.suits for v in self.values]

    def shuffle(self):
        if len(self.cards) != 52:
            self.cards = [Card(s, v) for s in self.suits for v in self.values]
        random.shuffle(self.cards)

    def deal(self):
        if len(self.cards) == 0:
            return None
        return self.cards.pop()


if __name__ == "__main__":
    deck = Deck()
    deck.shuffle()
    print("Deck shuffled.")
    print("Dealing 5 cards:")
    for _ in range(5):
        print(deck.deal())
    print(f"Cards left in deck: {len(deck.cards)}")

