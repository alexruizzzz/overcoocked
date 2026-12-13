from Dish import Dish
from Chef import Chef
import random
import pyxel

class Order:
    """
    Represents the order of a customer with a random recipe
    """
    RECIPES = ("gazpacho", "spanish omelette", "broken eggs with chorizo")
    RECIPE_POINTS = 100
    def __init__(self, recipe_time: int = 50, fps: int = 30):
        """
        
        """
        self.random_recipe = random.choice(self.RECIPES)
        self.__max_time = recipe_time * fps
        self.__time_left = self.__max_time
        self.__image = Dish(self.random_recipe).image
        self.__points = self.RECIPE_POINTS

    @property
    def random_recipe(self) -> str:
        return self.__random_recipe
    @random_recipe.setter
    def random_recipe(self, random_recipe: str):
        if not isinstance(random_recipe, str):
            raise TypeError("the recipe must be a string")
        elif random_recipe not in self.RECIPES:
            raise ValueError("the random recipe must be one in RECIPES")
        else:
            self.__random_recipe = random_recipe 

    @property
    def time_left(self) -> int:
        return self.__time_left
    @time_left.setter
    def time_left(self, time_left: int):
        if not isinstance(time_left, int):
            raise TypeError("time left must be an integer")
        else:
            self.__time_left = time_left

    @property
    def points(self) -> int:
        return self.__points
    @points.setter
    def points(self, points: int):
        if not isinstance(points, int):
            raise TypeError("points must be an integer")
        else:
            self.__points = points

    def order_expired(self) -> bool:
        """Returns true when the order time reaches 0 """
        if self.time_left <= 0:
            return True


    def update(self) -> None:
        """Make the timer works(decrease)"""
        if self.time_left > 0:
            self.time_left -= 1

    def draw(self, x: int, y: int) -> None:
        """Draws the order card with the sprite of the recipe to make and a time bar"""
        card_width = 32
        card_height = 28
        pyxel.rect(x, y, card_width, card_height, 1)
        pyxel.rectb(x, y, card_width, card_height, 7)
        #Recipe sprite
        pyxel.blt(x + 8, y + 2, *self.__image, colkey = 11)
        #Time bar with chaning colors with time
        time = self.time_left / self.__max_time
        bar_max_length = card_width - 4
        bar_length = int(bar_max_length * time)

        if time > 0.5:
            bar_color = 11
        elif time > 0.25:
            bar_color = 10
        else:
            bar_color = 8

        if bar_length > 0:
            pyxel.rect(x + 2, y + 21, bar_length, 4, bar_color)
