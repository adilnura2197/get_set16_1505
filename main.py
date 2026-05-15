class Game:
    company = "Ubisoft"

    def __init__(self, title, size):
        self.title = title
        self.size = size

    def show_info(self):
        print(f"Oyin: {self.title}")
        print(f"Hajmi: {self.size} GB")


g1 = Game("Far Cry", 45)
g2 = Game("Assassin Creed", 60)

g1.show_info()
print("----------")
g2.show_info()
