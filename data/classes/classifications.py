from enum import Enum

class Color(Enum):
    RED = 0
    BLUE = 1
    YELLOW = 2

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
    #                  coord    kind     extra_a    extra_b
    TOPLEFT          = ((0, 0), "outer", (1, 1),  (0, 1))
    BOTTOMLEFT       = ((0, 3), "outer", (-1, 1),  (-1, 0))
    TOPRIGHT         = ((3, 0), "outer", (1, -1), (0, 1))
    BOTTOMRIGHT      = ((3, 3), "outer", (-1, -1), (0, -1))
    INNERTOPLEFT     = ((1, 1), "inner", (0, 0),  (0, 1))
    INNERTOPRIGHT    = ((1, 2), "inner", (0, 0), (-1, 0))
    INNERBOTTOMLEFT  = ((2, 1), "inner", (0, 0),  (0, 1))
    INNERBOTTOMRIGHT = ((2, 2), "inner", (0, 0), (0, -1))
    NOTCORNER        = (None, None, None, None)

    def __new__(cls, coord, kind, frog_impulse, snake_impulse):
        obj = object.__new__(cls)
        obj._value_ = coord      # only this is used for lookup
        obj.kind = kind
        obj.frog_impulse = frog_impulse    # stored, never used for lookup
        obj.snake_impulse = snake_impulse
        return obj

    @classmethod
    def _missing_(cls, value):
        return cls.NOTCORNER

    @property
    def is_inner(self):
        return self.kind == "inner"

    @property
    def is_outer(self):
        return self.kind == "outer"
    
    