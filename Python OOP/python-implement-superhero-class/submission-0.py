class SuperHero:
    """
    A class to represent a superhero.

    Attributes:
        name (str): The superhero's name
        power (str): The superhero's main superpower
        health (int): The superhero's health points
    """

    def __init__(self, name: str, power: str, health: int):
        # TODO: Initialize the superhero's attributes here
        self.name = name
        self.power = power
        self.health = health


# TODO: Create Superhero instances
hero_batman = SuperHero("Batman", "Intelligence", 100)
hero_superman = SuperHero("Superman", "Strength", 150)

# TODO: Print out the attributes of each superhero
print(hero_batman.name)
print(hero_batman.power)
print(hero_batman.health)

print(hero_superman.name)
print(hero_superman.power)
print(hero_superman.health)
