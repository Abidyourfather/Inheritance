"""
Inheritance is a  porweful OOP concept thta allows you to create new classes based on exisiting classes.in this coding example, we'll create a Player class hierarchy for Bangladesh cricket and Football Players.
"""

#Parent Class/ Base Class/ Main Class
class Player:
    def __init__(self,name,age, gameName):
        self.name = name
        self.age = age
        self.gameName = gameName

    def display_info(self):
        print(f"Player: {self.name}")
        print(f"Age: {self.age}")
        print(f"Game: {self.gameName}")


#Child Class / Derived Class / Sub Class 
class CricketPlayer(Player):
    def __init__(self, name, age, batting_avg, bowling_avg):
        super().__init__(name, age, "Cricket")
        self.batting_avg = batting_avg
        self.bowling_avg = bowling_avg

    def display_info(self):
        super().display_info()
        print(f"Batting Average: {self.batting_avg}")
        print(f"Bowling Average: {self.bowling_avg}")

class FootballPlayer(Player):
    def __init__(self, name, age, position, goal):
        super().__init__(name, age, "Football")
        self.position = position
        self.goals = goal


    def display_info(self):
        super().display_info()
        print(f"Position: {self.position}")
        print(f"Career Goals: {self.goals}")

#Create Bangladeshi Cricket Player 
Mustafizur = CricketPlayer("Mustafizur Rahman ", 25 ,7, 36.74)  

#Create Bangladeshi Football Player
Hamza = FootballPlayer("Hamza Choudury" , 28 , "Attaking Midfielder", 4) 

# Display player information
print("--- Bangladesi Cricket Player ---")
Mustafizur.display_info()

print("\n--- Bangladesi Football Player ---")
Hamza.display_info()
