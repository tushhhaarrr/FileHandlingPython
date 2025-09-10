class Factory:
    def __init__(self, material, zips, pockets):
        self.material = material
        self.zips = zips
        self.pockets = pockets

    def Show(self):
        print(f"your materials are {self.material},{self.zips},{self.pockets}")
      
reebok = Factory("leather", 3, 2)
campus = Factory("NYlon", 3, 3)

reebok.Show()

