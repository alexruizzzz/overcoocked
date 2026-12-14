from Dish import Dish
from Ingredient import Ingredient
import random
import pyxel

class Order:
    """
    Represents the order of a customer with a random recipe
    """
    # Stablish recipes and their points and time of order
    RECIPES = ("gazpacho", "spanish omelette", "broken eggs with chorizo")
    RECIPE_POINTS = {"gazpacho": 10, "spanish omelette": 12, "broken eggs with chorizo": 12}
    RECIPE_FAILS = {"gazpacho": -5, "spanish omelette": -6, "broken eggs with chorizo": -6}
    RECIPE_TIMES = {"gazpacho": 48, "spanish omelette": 60, "broken eggs with chorizo": 60}
    RECIPE_INGREDIENTS = {
        "gazpacho": ("tomato", "onion"),
        "spanish omelette": ("potato", "onion", "eggs"),
        "broken eggs with chorizo": ("potato", "eggs", "chorizo"),
    }
    def __init__(self, fps: int = 30):
        """
        :param fps: fps = 30, used for time
        """
        self.random_recipe = random.choice(self.RECIPES) # Takes a random recipe to order
        self.recipe_time = self.RECIPE_TIMES[self.random_recipe] # Reads the time of the recipe ordered
        self.__points = self.RECIPE_POINTS[self.random_recipe] # Reads the points of the recipe ordered
        self.__max_time = self.recipe_time * fps # Stablish order time
        self.__time_left = self.__max_time
        self.__fail = self.RECIPE_FAILS[self.random_recipe] # Reads the points of a failed recipe
        self.__image = Dish(self.random_recipe).image # The sprite of the dish ordered
        self.__ingredients = [Ingredient(name) for name in self.RECIPE_INGREDIENTS[self.random_recipe]] # Ingredients of the dish ordered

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
    def recipe_time(self) -> int:
        return self.__recipe_time
    @recipe_time.setter
    def recipe_time(self, recipe_time: int):
        if not isinstance(recipe_time, int):
            raise TypeError("recipe time must be an integer")
        elif recipe_time not in self.RECIPE_TIMES.values():
            raise ValueError("recipe time must be one in RECIPE_TIMES")
        else:
            self.__recipe_time = recipe_time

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
        elif points not in self.RECIPE_POINTS.values():
            raise ValueError("the points of the recipe must be one in RECIPE_POINTS")
        else:
            self.__points = points

    @property
    def fail(self) -> int:
        return self.__fail
    @fail.setter
    def fail(self, fail: int):
        if not isinstance(fail, int):
            raise TypeError("fail points must be an integer")
        elif fail not in self.RECIPE_FAILS.values():
            raise ValueError("the fail points of the recipe must be one in RECIPE_FAILS")
        else:
            self.__fail = fail

    @property
    def ingredients(self) -> list[Ingredient]:
        return self.__ingredients

    def order_expired(self) -> bool:
        """Returns true when the order time reaches 0 """
        if self.time_left <= 0:
            return True


    def update(self) -> None:
        """Make the timer works(decrease)"""
        if self.time_left > 0:
            self.time_left -= 1

    def draw(self, x: int, y: int) -> None:
        """Draws the order card with the sprite of the recipe, the ingredients and a time bar"""
        card_width = 32
        card_height = 28
        pyxel.rect(x, y, card_width, card_height, 1)
        pyxel.rectb(x, y, card_width, card_height, 7)
        #Recipe sprite and ingredients
        pyxel.blt(x + 2, y + 2, *self.__image, colkey = 11)
        if len(self.__ingredients) == 2:
            y_ingredients = (0, 8)  
        else:
            y_ingredients = (-3, 3, 9)
        for i in range(len(self.__ingredients)):
            pyxel.blt(x + 18, y + y_ingredients[i], *self.__ingredients[i].image, colkey=11, scale=0.5)
       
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
