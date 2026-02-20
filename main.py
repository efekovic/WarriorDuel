import time
import random
import json

# --- 1. WARRIOR CLASS ---

class Warrior():
    def __init__(self, name, health, power):
        self.name = name
        self.__health = health
        self.power = power

    def attack(self, enemy):
        dice = random.randint(1, 10)
        
        if dice == 1:
            print(f"{self.name} attacked but MISSED! (Damage: 0)")
        elif dice == 10:
            damage = self.power * 2
            print(f"{self.name} SCORED A CRITICAL SHOT! (Damage: {damage})")
            enemy.take_damage(damage)
        else:
            print(f"{self.name} shot normally.")
            enemy.take_damage(self.power)
    
    def take_damage(self, amount):
        self.__health -= amount
        if self.__health < 0: self.__health = 0
        print(f"{self.name} took {amount} points of damage. (Health: {self.__health})")

    def remaining_health(self):
        return self.__health

# --- 2. JSON OPERATIONS (SCOREBOARD) ---

def update_scores(winner):
    file_name = "scores.json"
    
    # Let's try loading the old scores first.
    try:
        with open(file_name, "r", encoding="utf-8") as f:
            scores = json.load(f)
    except FileNotFoundError:
        # If the file doesn't exist (if playing for the first time), start with an empty dictionary.
        scores = {}

    # Increase the winner's score.
    if winner in scores:
        scores[winner] += 1
    else:
        scores[winner] = 1 # First win
        
    # Save the new scores to the file.
    with open(file_name, "w", encoding="utf-8") as f:
        json.dump(scores, f, ensure_ascii=False, indent=4)
        
    print(f"\nScore saved! {winner} has won a total of {scores[winner]} times.")
    print("Current Scoreboard:", scores)

# --- 3. GAME SETUP ---
# Name - Health - Power

p1 = Warrior("Khal", 100, 20)
p2 = Warrior("Night King", 120, 15)

print(f"--- {p1.name} vs {p2.name} ---")
time.sleep(1)

# --- 4. GAME LOOP ---

while p1.remaining_health() > 0 and p2.remaining_health() > 0:
    
    # Match 1
    p1.attack(p2)
    if p2.remaining_health() <= 0:
        print(f"\nWINNER: {p1.name}")
        update_scores(p1.name) # Save to JSON
        break
    
    time.sleep(1)
    print("-" * 30)

    # Match 2
    p2.attack(p1)
    if p1.remaining_health() <= 0:
        print(f"\nWINNER: {p2.name}")
        update_scores(p2.name) # Save to JSON
        break
        
    time.sleep(1)
    print("\n")