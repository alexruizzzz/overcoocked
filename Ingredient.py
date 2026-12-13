from Station import Station

class Ingredient:
    '''Represents the name of the individual ingredient in the kitchen (ej. Lettuce, Tomatoe...)'''

    def __init__(self, name: str):
        self.name = name


    @property
    def name(self):
            return self.__name

    @name.setter
    def name(self, name: str):
        ingredientes = ("onion", "tomato", "chorizo", "eggs", "potato")

        if not isinstance(name, str):
            raise TypeError("Name has to be a string")
        elif name.lower() not in ingredientes:
            raise ValueError("Name can't be empty")
        self.__name = name

    @property
    def image(self) -> tuple:
        # We use a dictionary to map the name of the ingredient to its image.
        IMAGES_RAW = {
            "chorizo": (0, 48, 32, 16, 16),
            "potato": (0, 16, 32, 16, 16),
            "onion": (0, 32, 32, 16, 16),
            "tomato": (0, 0, 32, 16, 16),
            "eggs": (0, 64, 32, 16, 16),
            "chopped_tomato": (0, 80, 32, 16, 16),
            "chopped_egg": (0, 96, 32, 16, 16),
            "chopped_onion": (0, 112, 32, 16, 16),
            "chopped_chorizo": (0, 132, 32, 16, 16),
        }
        return IMAGES_RAW[self.name]

class Dish:
    """This class is made for the name of the entire plate, ordered or cooked
    """
    def __init__(self, name: str):
        self.name = name
# Un plato contiene ingredientes. Inicializamos una lista vacía protegida.
        self.__ingredients: list[Ingredient] = []

    @property
    def name(self):
        return self.__name

    @name.setter
    def name(self, name):

        dishes = ("spanish omelette", "gazpacho", "broken eggs with chorizo")

        if not isinstance(name, str):
            raise TypeError("The dish has to be a str")
        elif name.lower() not in dishes:
            raise ValueError(f"Name cannot be empty or any other than: {dishes}.")
        self.__name = name

    @property
    def ingredients(self) -> list[Ingredient]:
        """It allows the list of ingredients to be read, but we prevent it from being entirely overwritten.
        """
        return self.__ingredients

    def add_ingredients(self, ingredient: Ingredient) -> None:
        ingredientes = ("onion", "tomato", "chorizo", "egg", "potato")
        if not isinstance(ingredient, Ingredient):
            raise TypeError("Ingredient has to be from the class Ingredient")
        elif ingredient not in ingredientes:
            raise ValueError(f"The ingredient of the dish has to be from the available ingredients: {ingredientes}.")
        self.__ingredients.append(ingredient)

    



    

