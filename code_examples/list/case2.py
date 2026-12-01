import random

# назви статів
STAT_NAMES = ["Strength", "Wisdom", "Intelligence", "Charisma", "Dexterity"]

# значення статів, на початку 0
stats = [0] * len(STAT_NAMES)

# назва стату для підвищення
chosen_stat = input("\nОберіть характеристику для покращення: ")

# випадкове число від 5 до 10
bonus = random.randint(5, 10)

# TODO: ваш код
