import random
import pyxel

class Chef:
    """ A first version of the Chef class for the final project. It just
    contains properties and setters. It may or not have a dish """
    def __init__(self, x: int, y: int):
        """ Init method of the class
        :param x: the x of the chef
        :param y: the y of the chef
        """
        self.x = x
        self.y = y
        # The initial sprite will be always the same, so no parameter is needed
        # In Pyxel the image is a tuple with the coordinates of the image in
        # the image bank.
        # The tuple is (image_bank, starting_x, starting_y, horizontal_size,
        # vertical_size)
        # It would be a good idea to make the sprite read-only, we will see how
        # to do it in next lectures
        self.image = (0, 0, 0, 16, 16)
        value = random.randint(0, 1)
        if value == 1:
            self.has_dish = True
        else:
            self.has_dish = False

    def move(self, direction: str, board_width: int, board_height: int):
        direction = direction.lower()
        
        if direction == "right" and self.x + self.image[3] < board_width:
            self.x += 1
        elif direction == "left" and self.x > 0:
            self.x -= 1
        elif direction == "up" and self.y > 0:
            self.y -= 1
        elif direction == "down" and self.y + self.image [4] < board_height:
            self.y += 1

    @property
    def x(self) -> int:
        return self.__x

    @property
    def y(self) -> int:
        return self.__y

    @property
    def image(self) -> tuple:
        return self.__image

    @property
    def has_dish(self) -> bool:
        return self.__has_dish

    @x.setter
    def x(self, x: int):
        if not isinstance(x, int):
            raise TypeError("The x position must be an int")
        elif x < 0:
            raise ValueError("The x cannot be negative")
        else:
            self.__x = x

    @y.setter
    def y(self, y: int):
        if not isinstance(y, int):
            raise TypeError("The y position must be an int")
        elif y < 0:
            raise ValueError("The y cannot be negative")
        else:
            self.__y = y

    @image.setter
    def image(self, image: tuple):
        if not isinstance(image, tuple):
            raise TypeError("The image must be a tuple with 5 elements")
        elif len(image) != 5:
            raise ValueError("The image must be a tuple with 5 elements")
        else:
            self.__image = image

    @has_dish.setter
    def has_dish(self, dish: bool):
        if not isinstance(dish, bool):
            raise TypeError("The has_dish attribute must be bool")
        else:
            self.__has_dish = dish
#Aqui el chef
