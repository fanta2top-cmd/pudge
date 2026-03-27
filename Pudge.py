class Warrior:
    def __init__(self, name):
        self.name = name
        self.hp = 100

    def hit(self, monster):
        monster.hp -= 20
        print(f"️ {self.name} вдарив Пуджа! У монстра залишилось {monster.hp} HP.")

class Monster:
    def __init__(self, name):
        self.name = name
        self.hp = 150

    def hook(self, warrior):
        warrior.hp -= 15
        print(f" {self.name} кинув хук! У воїна залишилось {warrior.hp} HP.")


hero = Warrior("Лицар")
pudge = Monster("Пудж")


hero.hit(pudge)
pudge.hook(hero)
hero.hit(pudge)