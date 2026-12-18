from data.classes.classifications import *

class Mushroom:
    def __init__(self, typeNum, colorNum):
        self.mushroomType = MushroomType(typeNum)
        self.color = Color(colorNum)