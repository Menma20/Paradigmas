# Punto 1 y 2: Clase Player
class Player:
    def __init__(self, name, age, position, goals=0):
        self.name = name
        self.age = age
        self.position = position
        self.goals = goals

    # Método para aumentar goles
    def score(self, amount=1):
        self.goals += amount
        print(f"{self.name} anotó {amount} gol(es). Total: {self.goals}")

    # Punto 2: Método transfer
    def transfer(self, new_team):
        print(f"{self.name} ha sido transferido al equipo {new_team}.")


# Punto 3: Clase Coach
class Coach:
    def __init__(self, name, experience_years):
        self.name = name
        self.experience_years = experience_years

    # Método para dar instrucciones
    def give_instructions(self):
        print(f"{self.name} dice: ¡Jueguen en equipo y presionen alto!")

# Pruebas

player1 = Player("Juan", 19, "Delantero")
player1.score()
player1.score(2)
player1.transfer("Barcelona FC")

coach1 = Coach("Carlos", 10)
coach1.give_instructions()