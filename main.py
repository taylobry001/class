#making class
class Species:

    av_traits = ["Night vision", "Exoskeleton", "Sharp teeth", "Sharp Claws", "Strong legs", "Hard skin"]

    def __init__(self, name, trait):
        self.name = name
        self.trait = trait
        self.description = self.Data

    player_input = input("Species Name: ").capitalize()

    print(f"Available trait {av_traits}")

    time.sleep(0.11)

    player_input2 = input("Enter your desired trait: ").upper()
    if player_input2 not in av_traits:
        print(f"Invalid trait {player_input}")

    time.sleep(0.1)

    def display(self):
        print("\n" + 45 * "=")
        print(f"SPECIES DATA: {self.name}")
        print(f"CATEGORY:     {self.category}")
        print(f"TRAIT:        {self.trait}")
        print(45 * "=")

    my_creature = Species(name_input, trait_input)

    my_creature.display()
