-- WARRIORDUEL --

A turn-based warrior battle game played in the terminal. Two warriors fight each other in rounds, with dice rolls determining the outcome of each attack. Wins are tracked and saved to a local scoreboard.

* Gameplay

Each round, both warriors take turns attacking. The result of each attack is determined by a dice roll (1–10):

Roll: 1		Outcome: Miss - no damage
Roll: 2-9	Outcome: Normal attack - standard damage
Roll: 10	Outcome: Critical Hit - Double damage

The fight continues until one warrior's health reaches zero.

* Reuqirements

Python 3.X 
no external libraries needed

* Run the game

python main.py

* Scoreboard

After each battle, the winner's score is saved to scores.json. The file is created automatically on the first run and updated after every match.

* Customization

You can easily change the warriors at the bottom of main.py

Warrior(name, health, power) — higher power means more damage per normal hit.



























