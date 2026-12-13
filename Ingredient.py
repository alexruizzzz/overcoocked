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
            "chopped_chorizo": (0, 128, 32, 16, 16),
            "chopped_potato": (0, 144, 32, 16, 16)
        }
        # Select chopped sprite key when state is chopped
        if self.__state == "chopped":
            key = "chopped_egg" if self.__name == "eggs" else f"chopped_{self.__name}"
            if key in images_map:
                return images_map[key]
        return images_map[self.__name]

    



    

