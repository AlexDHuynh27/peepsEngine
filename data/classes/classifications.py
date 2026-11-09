from enum import Enum

class Color(Enum):
    RED = 1
    BLUE = 2
    YELLOW = 3

class MushroomType(Enum):
    CHODE = 1
    SKINNY = 2
    CIRCUMCISED = 3
    UNCIRCUMCISED = 4


class Animal(Enum):
    FROG = 1
    TURTLE = 2
    SNAKE = 3
    GATOR = 4

class CornerType(Enum):
    TOPLEFT = (1, 1)
    BOTTOMLEFT = (-1, 1)
    