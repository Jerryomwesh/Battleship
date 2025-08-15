import random

# --- Decorator for Logging Attacks ---
def log_attack(func):
    def wrapper(self, *args, **kwargs):
        damage = func(self, *args, **kwargs)
        print(f"{self.name} attacks for {damage} damage.")
        return damage
    return wrapper

# --- Base Character Class ---
class Character:
    def __init__(self, name, hp, damage):
        self.name = name
        self.hp = hp
        self.damage = damage

    @log_attack
    def attack(self):
        return random.randint(self.damage // 2, self.damage)


    def take_damage(self, amount):
        self.hp -= amount

# --- Player Subclasses ---
class Wizard(Character):
    def __init__(self):
        super().__init__("Wizard", hp=70, damage=150)

class Elf(Character):
    def __init__(self):
        super().__init__("Elf", hp=100, damage=100)

class Human(Character):
    def __init__(self):
        super().__init__("Human", hp=150, damage=20)

# --- Enemy Class ---
class Dragon(Character):
    def __init__(self):
        super().__init__("Dragon", hp=300, damage=50)

# --- Character Factory ---
def choose_character(choice):
    if choice == '1':
        return Wizard()
    elif choice == '2':
        return Elf()
    elif choice == '3':
        return Human()
    else:
        return None

# --- Battle Function ---
def battle(player, dragon):
    print("\n---------------------------------------")
    print(f"You have chosen the {player.name}!")
    print(f"{player.name} HP: {player.hp}")
    print(f"{player.name} Damage: {player.damage}")

    while player.hp > 0 and dragon.hp > 0:
        # Player attacks
        damage = player.attack()
        dragon.take_damage(damage)
        print(f"Dragon HP is now {dragon.hp}")

        if dragon.hp <= 0:
            print(" The Dragon has lost the battle!")
            break

        # Dragon attacks
        damage = dragon.attack()
        player.take_damage(damage)
        print(f"{player.name} HP is now {player.hp}")

        if player.hp <= 0:
            print(f" The {player.name} has lost the battle!")
            break

# --- Game Loop ---
def game():
    while True:
        print("\nChoose your character:")
        print("1) Wizard")
        print("2) Elf")
        print("3) Human")
        print("4) Exit Game")
        choice = input("Enter the number of your character: ")

        if choice == '4':
            print("Thanks for playing! Goodbye.")
            break

        player = choose_character(choice)
        if not player:
            print("Unknown character. Please choose 1, 2, 3, or 4.")
            continue

        dragon = Dragon()
        battle(player, dragon)

        play_again = input("\nDo you want to play again? (yes/no): ").lower()
        if play_again != "yes":
            print("Thanks for playing! See you next time.")
            break

# --- Start Game ---
if __name__ == "__main__":
    game()
