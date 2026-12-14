import json
class Ingredient:
    """Represents an individual ingredient in the kitchen with its preparation state."""

    def __init__(self, name: str, state: str = "raw") -> None:
        """
        :param name: The name of the ingredient
        :param state: The state of the ingredient, raw, chopped or cooked
        """
        self.name = name
        self.state = state

        # Load ingredients constants from config.json
        with open("config.json", "r", encoding="utf-8-sig") as file:
            data = json.load(file)

        self.__ingredients = data["INGREDIENTS"]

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
        images_map = self.__ingredients
        # Select chopped sprite key when state is chopped
        if self.__state == "chopped":
            key = "chopped_egg" if self.__name == "eggs" else f"chopped_{self.__name}"
            if key in images_map:
                return images_map[key]
        return images_map[self.__name]



    



    

