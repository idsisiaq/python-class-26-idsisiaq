# Starting file for PROJECT 3
# Include your course number, student first and last name, and date in the comment header
# Manav Patel, CS31, 11/22/26

import random 

classes = ["Warrior", "Mage", "Rogue", "Cleric", "Paladin", "Ranger", "Bard", "Druid", "Monk", "Sorcerer", "Warlock", "Necromancer"]
titles = ["the Brave", "the Wise", "the Swift", "the Mighty", "the Cunning", "the Fearless", "the Just", "the Merciful", "the Valiant", "the Bold"] 

enemy_name = ["Owlbear", "Mimic", "Troll", "Beholder", "Mind Flayer","Wraith", "Hydra", "Gargoyle", "Ogre", "Displacer Beast"]

# Funtion to generate character
def character_generator(name):

    # random num  + if/else for race
    race_roll = random.randint(1, 7)
    
    if race_roll == 1:
        race = "Human"
    elif race_roll == 2:
        race = "Elf"
    elif race_roll == 3:
        race = "Dwarf"
    elif race_roll == 4:
        race = "Halfling"
    elif race_roll == 5:
        race = "Orc"
    elif race_roll == 6:
        race = "Tiefling"
    else:
        race = "Dragonborn"
    
    character = {
        "name": name,
        "race": race,
        "class": random.choice(classes),
        "title": random.choice(titles),
        "hp": random.randint(50, 100),
        "strength": random.randint(1, 10),
        "stamina": random.randint(1, 10),
        "speed": random.randint(1, 10),
        "intelligence": random.randint(70, 150),
    }
    return character

# Function to output character stats
def display_character(character):
    print("\n~~~~~~~~~~~~~~~~~~~~ Character Details ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
    print(f"Name:         {character['name']} {character['title']}")
    print(f"Race:         {character['race']}")
    print(f"Class:        {character['class']}")
    print(f"HP:           {character['hp']}")
    print(f"Strength:     {character['strength']}")
    print(f"Stamina:      {character['stamina']}")
    print(f"Speed:        {character['speed']}")
    print(f"Intelligence: {character['intelligence']}")
    print("=====================================================================")

# Function for battle simulator
def fight(player, enemy):

    player_hp = player["hp"]
    enemy_hp = enemy["hp"]

    round_counter = 1

    print("\n~~~~~~~~~~~~~~~~~~~~~~~~~~~~~ Fight Begins! ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

    while player_hp > 0 and enemy_hp > 0:
        print("\n--- Round", round_counter, "---")
        round_counter += 1

        # Damage system
        damage = random.randint(1, 10) + player["strength"]
        enemy_hp -= damage
        print(f"{player['name']} attacks {enemy['name']} for {damage}")

        if enemy_hp > 0:
            damage = random.randint(1, 10) + enemy["strength"]
            player_hp -= damage
            print(f"{enemy['name']} attacks {player['name']} for {damage}")
        

        # Healing system
        if player_hp > 0 and random.randint(1, 5) == 1:
            healing = random.randint(5, 15)
            player_hp = min(player["hp"], player_hp + healing)
            print()
            print(f"{player['name']} heals for {healing} HP!")

        if enemy_hp > 0 and random.randint(1, 5) == 1:
            healing = random.randint(5, 15)
            enemy_hp = min(enemy["hp"], enemy_hp + healing)
            print()
            print(f"{enemy['name']} heals for {healing} HP!")
        print()
        print(f"{player['name']} HP: {max(0, player_hp)}")
        print(f"{enemy['name']} HP: {max(0, enemy_hp)}")

    
    print("\n****************************")

    if player_hp <= 0 and enemy_hp <= 0:
        print("It's a draw!")
    elif player_hp <= 0:
        print(f"{enemy['name']} wins!")
    else:
        print(f"{player['name']} wins!")

    print(f"Your remaining HP: {max(0, player_hp)}")
    print(f"Enemy remaining HP: {max(0, enemy_hp)}")


#
print("~~~~~*~~~*~~~~~*~~~*~~~~~*~~~*")
print("| Random Character Generator |")
print("~~~~~*~~~*~~~~~*~~~*~~~~~*~~~*\n")

create = ""
create = input("Would you like to create a character? (y/n): ").strip().lower()


# Validation
while create != "y" and create != "n":
    print("Invalid input! Type y or n.")
    create = input("Would you like to create a character? (y/n): ").strip().lower()

while create == "y":

    player_name = input("Enter your character's name: ").strip()
    player = character_generator(player_name)
    display_character(player)

    battle = ""
    battle = input("Would you like to battle another character? (y/n): ").lower().strip()
    
   
    while battle != "y" and battle != "n":
        print("Invalid input! Type y or n.")
        battle = input("Would you like to battle another character? (y/n): ").strip().lower()

   
    while battle == "y":
        enemy = character_generator(random.choice(enemy_name))
        print("\n Your opponent appears...")
        display_character(enemy)
        fight(player, enemy)

        battle = ""
        print()
        battle = input("Would you like to battle again? (y/n): ").strip().lower()

        
        
        while battle != "y" and battle != "n":
            print("Invalid input! Type y or n.")
            battle = input("Would you like to battle again? (y/n): ").strip().lower()

    create = ""
    create = input("\nWould you like to genrate a new character? (y/n): ").strip().lower()
    while create != "y" and create != "n":
        print("Invalid input! Type y or n.")
        create = input("Would you like to genrate a new character? (y/n): ").strip().lower()



print("\nThank you for playing!!")
        
        
