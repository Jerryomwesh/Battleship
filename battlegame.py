# Fantasy Battle Game – Complete Version

# --- Character Stats ---

import random




characters = {
    "Wizard": {"hp": 70, "damage": 150},
    "Elf": {"hp": 100, "damage": 100},
    "Human": {"hp": 150, "damage": 20}
}

# --- Dragon Stats Template ---
dragon_template = {"hp": 300, "damage": 50}

# --- Outer Game Loop ---
while True:
    # --- Character Selection Loop ---
    while True:
        print("\nChoose your character:")
        print("1) Wizard")
        print("2) Elf")
        print("3) Human")
        print("4) Exit Game")
        character_choice = input("Enter the number of your character: ")

        if character_choice== '4':
            print("Thanks for playing! Goodbye.")
            exit()

        if character_choice == '1':
            character = "Wizard"
            break
        elif character_choice == '2':
            character = "Elf"
            break
        elif character_choice == '3':
            character = "Human"
            break
        else:
            print("Unknown character. Please choose 1, 2, 3,4.\n")

    # --- Assign Stats ---
    my_hp = characters[character]["hp"]
    my_damage = characters[character]["damage"]
    dragon_hp = dragon_template["hp"]
    dragon_damage = dragon_template["damage"]

    # --- Confirm Selection ---
    print("\n---------------------------------------")
    print(f"You have chosen the {character}!")
    print(f"{character} HP: {my_hp}")
    print(f"{character} Damage: {my_damage}")

    # --- Battle Loop ---
    while True:

        # Player attacks
        player_attack = random.randint(my_damage // 2, my_damage)
        dragon_hp = dragon_hp - player_attack
        print(f"\nThe {character} attacked the Dragon for {player_attack} damage! Dragon HP is now {dragon_hp}")


        if dragon_hp <= 0:
            print("🎉 The Dragon has lost the battle!")
            break

        # Dragon attacks
        dragon_attack = random.randint(dragon_damage // 2, dragon_damage)
        my_hp = my_hp - dragon_attack
        print(f"The Dragon attacked the {character} for {dragon_attack} damage! {character} HP is now {my_hp}")


        if my_hp <= 0:
            print(f"💀 The {character} has lost the battle!")
            break

    # --- Play Again Prompt ---
    play_again = input("\nDo you want to play again? (yes/no): ").lower()
    if play_again != "yes":
        print("Thanks for playing! See you next time.")
        break
