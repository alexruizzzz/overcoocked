class Ingredient:
    """Represents an individual ingredient in the kitchen with its preparation state."""

    def __init__(self, name: str, state: str = "raw") -> None:
        # Initialize ingredient name and preparation state
        self.name = name
        self.state = state

    @property
    def name(self) -> str:
        return self.__name

    @name.setter
    def name(self, name: str) -> None:
        valid_ingredients = ("onion", "tomato", "chorizo", "eggs", "potato")
        if not isinstance(name, str):
            raise TypeError("Name has to be a string")
        elif name.lower() not in valid_ingredients:
            raise ValueError(f"Ingredient must be one of: {valid_ingredients}")
        self.__name = name.lower()

    @property
    def state(self) -> str:
        return self.__state

    @state.setter
    def state(self, state: str) -> None:
        valid_states = ("raw", "chopped", "cooked")
        if not isinstance(state, str):
            raise TypeError("State has to be a string")
        elif state.lower() not in valid_states:
            raise ValueError(f"State must be one of: {valid_states}")
        self.__state = state.lower()

    def is_choppable(self) -> bool:
        """Returns True if the ingredient can be chopped (eggs cannot be chopped)."""
        choppable_items = ("onion", "tomato", "chorizo", "potato")
        return self.__name in choppable_items and self.__state == "raw"

    def chop(self) -> None:
        """Changes the ingredient state from raw to chopped if it is choppable."""
        if self.is_choppable():
            self.__state = "chopped"

    @property
    def image(self) -> tuple:
        """Returns the Pyxel sprite tuple matching the raw or chopped ingredient."""
        images_map = {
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
        # Select chopped sprite key when state is chopped
        if self.__state == "chopped":
            key = "chopped_egg" if self.__name == "eggs" else f"chopped_{self.__name}"
            if key in images_map:
                return images_map[key]
        return images_map[self.__name]


class Dish:
    """Represents a plate that can be empty, hold ingredients, or hold a finished recipe."""

    def __init__(self, name: str = "") -> None:
        # Empty string "" means an empty plate or an unplated mix of ingredients
        self.name = name
        self.__ingredients: list[Ingredient] = []

    @property
    def name(self) -> str:
        return self.__name

    @name.setter
    def name(self, name: str) -> None:
        valid_dishes = (
            "",
            "spanish omelette",
            "gazpacho",
            "broken eggs with chorizo",
            "ruined gazpacho",
            "ruined spanish omelette",
            "ruined broken eggs with chorizo",
        )
        if not isinstance(name, str):
            raise TypeError("The dish name has to be a str")
        elif name.lower() not in valid_dishes:
            raise ValueError(f"Dish name must be one of: {valid_dishes}")
        self.__name = name.lower()

    @property
    def ingredients(self) -> list[Ingredient]:
        """Allows reading the list of ingredients without allowing external overwrite."""
        return self.__ingredients

    @property
    def image(self) -> tuple:
        """Returns the sprite tuple for the plated dish or empty plate."""
        dish_sprites = {
            "": (0, 0, 48, 16, 16),
            "gazpacho": (0, 16, 48, 16, 16),
            "spanish omelette": (0, 32, 48, 16, 16),
            "broken eggs with chorizo": (0, 48, 48, 16, 16),
            "ruined gazpacho": (0, 32, 48, 16, 16),
            "ruined spanish omelette": (0, 80, 48, 16, 16),
            "ruined broken eggs with chorizo": (0, 80, 48, 16, 16),
        }
        return dish_sprites[self.__name]

    def is_empty(self) -> bool:
        """Returns True if the plate has no ingredients and no finished recipe."""
        return len(self.__ingredients) == 0 and self.__name == ""

    def add_ingredient(self, ingredient: Ingredient) -> None:
        """Adds a single Ingredient object onto the plate."""
        if not isinstance(ingredient, Ingredient):
            raise TypeError("Ingredient must be an instance of Ingredient")
        self.__ingredients.append(ingredient)

    def chop_ingredients(self) -> bool:
        """Chops all choppable ingredients currently on an uncooked plate."""
        if self.__name != "":
            return False
        chopped_any = False
        for ingredient in self.__ingredients:
            if ingredient.is_choppable():
                ingredient.chop()
                chopped_any = True
        return chopped_any

    def transfer_to(self, other_dish: "Dish") -> None:
        """Dumps all ingredients from this plate into another plate and empties this one."""
        if not isinstance(other_dish, Dish):
            raise TypeError("Target must be a Dish instance")
        for ingredient in self.__ingredients:
            other_dish.add_ingredient(ingredient)
        # Clear the chef's plate while keeping the merged ingredients on the table's plate
        self.clear()

    def copy_from(self, other_dish: "Dish") -> None:
        """Moves a finished dish from an appliance onto this plate and clears the appliance."""
        if not isinstance(other_dish, Dish):
            raise TypeError("Source must be a Dish instance")
        self.__name = other_dish.name
        self.__ingredients = list(other_dish.ingredients)
        other_dish.clear()

    def clear(self) -> None:
        """Empties all ingredients and resets the dish name (used when trashing food)."""
        self.__ingredients.clear()
        self.__name = ""

    



    

