# Abstraction Practice Exercise: Instrument Classes

# ============================================================================
# Task 1: Define a Base Class
# ============================================================================
# Define a base class called `Instrument` with the following attributes:
# - name (a string)
# - material (a string)
# Add abstract methods:
# - play_sound: should raise NotImplementedError
# - tune: should raise NotImplementedError
# Add a method `display_info` to the `Instrument` class that returns the name and material as a string.

class Instrument:
    # Write your code here
    def __init__(self, name, material):
        self.name = name
        self.material = material

    def play_sound(self):
        raise NotImplementedError("Subclasses must implement this method")

    def tune(self):
        raise NotImplementedError("Subclasses ust implement this method")

    def display_info(self):
        return f"{self.name} is made of {self.material}."


# ============================================================================
# Task 2: Define Child Classes
# ============================================================================
# Define two child classes that inherit from `Instrument`:
# - `Guitar`
#   - Additional attribute: `number_of_strings` (an integer)
#   - Implement the `play_sound` and `tune` methods to print messages about playing and tuning the guitar.
#   - Override the `display_info` method to include the number of strings.
# - `Flute`
#   - Additional attribute: `type` (a string, e.g., "Transverse", "Recorder")
#   - Implement the `play_sound` and `tune` methods to print messages about playing and tuning the flute.
#   - Override the `display_info` method to include the type of flute.

class Guitar(Instrument):
    # Write your code here
    def __init__(self, name, material, number_of_strings):
        super().__init__(name, material)
        self.strings = number_of_strings

    def play_sound(self):
        return f"{self.name} is strummed."

    def tune(self):
        return f"{self.name}'s pegs are adjusted."

    def display_info(self):
        return f"{self.name} is made of {self.material} and has {self.strings} strings."


class Flute(Instrument):
    # Write your code here
    def __init__(self, name, material, type):
        super().__init__(name, material)
        self.type = type

    def play_sound(self):
        return f"{self.name} is blown into."

    def tune(self):
        return f"{self.name}'s headjoint is adjusted."

    def display_info(self):
        return f"{self.name} is made of {self.material} and is a {self.type}."


# ============================================================================
# Task 3: Initialize Objects
# ============================================================================
# Create objects of both `Guitar` and `Flute` classes with appropriate values.

guitar = Guitar("Spike", "wood", 6)
flute = Flute("Stone", "metal", "recorder")


# ============================================================================
# Task 4: Use the Methods
# ============================================================================
# Use the `display_info`, `play_sound`, and `tune` methods on your objects 
# and print the results.

print(guitar.display_info())
print(flute.display_info())

print(guitar.play_sound())
print(flute.play_sound())

print(guitar.tune())
print(flute.tune())
