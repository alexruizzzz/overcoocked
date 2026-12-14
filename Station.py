import pyxel
import json
from Chef import Chef
from Ingredient import Ingredient
from Dish import Dish

class Station:
    """Represents a kitchen tile/station and handles chef interactions."""

    def __init__(self, station_x: int, station_y: int, station_type: str, sprite: list, base_sprite, colkey, dish) -> None:
        """
        :param station_x: The x coordinate of the station
        :param station_y: The y coordinate of the station
        :param sprite: The sprite of the station
        :param base_sprite: The base sprite of the station
        :param colkey: Colkey helps erasing the outlayer of some sprites
        :param dish: A class Dish object
        """
        self.station_x = station_x
        self.station_y = station_y
        self.station_type = station_type
        self.sprite = sprite
        self.base_sprite = base_sprite
        self.colkey = colkey
        self.dish = dish
        self.appliance_dish = None

        # Load dishes and appliance dishes constants from config.json
        with open("config.json", "r", encoding="utf-8-sig") as file:
            data = json.load(file)
        self.__appliance_dishes = data["APPLIANCE_DISHES"]
        self.__dishes = data["DISHES"]

    @property
    def station_x(self) -> int:
        return self.__station_x

    @station_x.setter
    def station_x(self, station_x: int) -> None:
        if not isinstance(station_x, int):
            raise TypeError("Position must be an integer")
        self.__station_x = station_x

    @property
    def station_y(self) -> int:
        return self.__station_y

    @station_y.setter
    def station_y(self, station_y: int) -> None:
        if not isinstance(station_y, int):
            raise TypeError("Position must be an integer")
        self.__station_y = station_y

    @property
    def station_type(self) -> str:
        return self.__station_type

    @station_type.setter
    def station_type(self, station_type: str) -> None:
        station_types = [
            "ON", "EG", "CH", "T", "KB", "BL", "SV",
            ".", ",", "W", "PS", "BN", "SK",
            "TM", "PT", "PN", "PL", "RT",
        ]
        if not isinstance(station_type, str):
            raise TypeError("station type must be a string")
        elif station_type not in station_types:
            raise ValueError("the station type must be one between " + str(station_types))
        self.__station_type = station_type

    @property
    def sprite(self) -> list:
        return self.__sprite

    @sprite.setter
    def sprite(self, sprite: list) -> None:
        if not isinstance(sprite, list):
            raise TypeError("sprite must be a list of integers")
        self.__sprite = sprite

    @property
    def base_sprite(self):
        return self.__base_sprite

    @base_sprite.setter
    def base_sprite(self, base_sprite) -> None:
        if not isinstance(base_sprite, list) and base_sprite is not None:
            raise TypeError("base_sprite must be a list of integers or None")
        self.__base_sprite = base_sprite

    @property
    def colkey(self):
        return self.__colkey

    @colkey.setter
    def colkey(self, colkey) -> None:
        if not isinstance(colkey, int) and colkey is not None:
            raise TypeError("colkey must be a number or None")
        self.__colkey = colkey

    @property
    def dish(self):
        return self.__dish

    @dish.setter
    def dish(self, dish) -> None:
        if dish is not None and not isinstance(dish, Dish):
            raise TypeError("dish must be a Dish instance or None")
        self.__dish = dish

    @property
    def appliance_dish(self):
        return self.__appliance_dish

    @appliance_dish.setter
    def appliance_dish(self, appliance_dish) -> None:
        if appliance_dish is not None and not isinstance(appliance_dish, Dish):
            raise TypeError("appliance_dish must be a Dish instance or None")
        self.__appliance_dish = appliance_dish

    def draw(self) -> None:
        """Draws the station tile, any placed plate, or processed food inside an appliance."""
        if self.__base_sprite is not None:
            pyxel.blt(self.station_x, self.station_y, *self.__base_sprite)
        if self.__colkey is not None:
            pyxel.blt(self.station_x, self.station_y, *self.__sprite, colkey=self.__colkey)
        else:
            pyxel.blt(self.station_x, self.station_y, *self.__sprite)

        # Don´t draw the dishes on top of the dishes tile
        if self.__dish is not None and self.__station_type != "PL":
            self._draw_dish_on_station()
        if self.__appliance_dish is not None:
            self._draw_appliance_status()

    def _draw_dish_on_station(self) -> None:
        """Renders a plate resting on a counter, showing raw ingredients or a finished dish."""
        if self.__dish.name == "":
            pyxel.blt(self.station_x, self.station_y, *tuple(self.__dishes[""]), colkey=11)
            for idx in range(len(self.__dish.ingredients)):
                pyxel.blt(self.station_x, self.station_y - (idx * 2), *self.__dish.ingredients[idx].image, colkey=11, scale = 0.65)
        else:
            pyxel.blt(self.station_x, self.station_y, *self.__dish.image, colkey=11)

    def _draw_appliance_status(self) -> None:
        """Draws the custom sprite for processed food waiting inside the blender or frying pan."""
        appliance_sprites = self.__appliance_dishes
        if self.__appliance_dish.name in appliance_sprites:
            sprite = appliance_sprites[self.__appliance_dish.name]
            pyxel.blt(self.station_x, self.station_y, *sprite, colkey=11)

    def interaction(self, chef: Chef, orders: list = None) -> None:
        """Works interaction depending on the station type and chef state."""
        crate_stations = ("ON", "EG", "CH", "TM", "PT")
        counter_stations = ("T", "PS", "RT")

        if self.__station_type in crate_stations:
            self._interact_crate(chef)
        elif self.__station_type == "PL":
            self._interact_plate_stack(chef)
        elif self.__station_type in counter_stations:
            self._interact_counter(chef)
        elif self.__station_type == "BN":
            self._interact_trash(chef)
        elif self.__station_type == "SV":
            return self.interact_serve(chef, orders)
        elif self.__station_type == "KB":
            self._interact_cutting_board(chef)
        elif self.__station_type in ("BL", "PN"):
            self._interact_appliance(chef)

    def _interact_crate(self, chef: Chef) -> None:
        """Adds one raw ingredient to the chef's plate from an unlimited ingredient crate."""
        crate_map = {
            "ON": "onion",
            "EG": "eggs",
            "CH": "chorizo",
            "TM": "tomato",
            "PT": "potato",
        }
        if chef.dish is not None and chef.dish.name == "":
            chef.dish.add_ingredient(Ingredient(crate_map[self.__station_type]))

    def _interact_plate_stack(self, chef: Chef) -> None:
        """Allows Chef 2 with empty hands to pick up a new empty plate."""
        if chef.chef_id == 2 and chef.dish is None:
            chef.dish = Dish()

    def _interact_counter(self, chef: Chef) -> None:
        """Handles picking up, placing down, or merging uncooked plates on counters and pass tiles."""
        if chef.dish is None and self.__dish is not None:
            chef.dish = self.__dish
            self.__dish = None
        elif chef.dish is not None and self.__dish is None:
            self.__dish = chef.dish
            chef.dish = None
        elif (
            chef.dish is not None
            and not chef.dish.is_empty()
            and chef.dish.name == ""
            and self.__dish is not None
            and self.__dish.name == ""
        ):
            chef.dish.transfer_to(self.__dish)

    def _interact_trash(self, chef: Chef) -> None:
        """Empties the food from the chef's plate while keeping the empty plate in hand."""
        if chef.dish is not None and not chef.dish.is_empty():
            pyxel.play(1, 5) # Plays bin sound
            chef.dish.clear()

    def interact_serve(self, chef: Chef, orders: list = None):
        """Makes chef 1 interact wihth the serving counter and chek if its an order"""
        if chef.chef_id == 1 and chef.dish is not None and not chef.dish.is_empty():
            result = False
            if orders is not None:
                for order in orders:
                    if order.random_recipe == chef.dish.name: # When a correct order is fulfilled, remove the order and add the points
                        result = order.points
                        orders.remove(order)
                        break
            chef.dish = None
            return result
        return None

    def _interact_cutting_board(self, chef: Chef) -> None:
        """Chops all choppable ingredients on the chef's plate when facing a cutting board."""
        if chef.dish is not None and not chef.dish.is_empty() and chef.dish.name == "":
            chef.dish.chop_ingredients()

    def _interact_appliance(self, chef: Chef) -> None:
        """Processes dumped ingredients in blender/pan or serves the finished dish onto an empty plate."""
        if chef.dish is None:
            return

        if not chef.dish.is_empty() and chef.dish.name == "" and self.__appliance_dish is None:
            # Dump ingredients into empty appliance and process recipe immediately
            recipe_name = self._evaluate_recipe(chef.dish.ingredients)
            self.__appliance_dish = Dish(recipe_name)
            pyxel.play(1, 2) # Plays the cooking sound
            chef.dish.clear()
        elif chef.dish.is_empty() and self.__appliance_dish is not None:
            # Scoop processed food out of the appliance using an empty plate
            chef.dish.copy_from(self.__appliance_dish)
            self.__appliance_dish = None

    def _evaluate_recipe(self, ingredients: list) -> str:
        """Checks whether dumped ingredients match an exact recipe or return the specific ruined mix."""
        current = sorted((ing.name, ing.state) for ing in ingredients)

        if self.__station_type == "BL":
            gazpacho = sorted([("tomato", "chopped"), ("onion", "chopped")])
            return "gazpacho" if current == gazpacho else "ruined gazpacho"

        if self.__station_type == "PN":
            omelette = sorted([("potato", "chopped"), ("onion", "chopped"), ("eggs", "raw")])
            broken_eggs = sorted([("potato", "chopped"), ("eggs", "raw"), ("chorizo", "chopped")])
            if current == omelette:
                return "spanish omelette"
            elif current == broken_eggs:
                return "broken eggs with chorizo"
            has_chorizo = any(ing.name == "chorizo" for ing in ingredients)
            return "ruined broken eggs with chorizo" if has_chorizo else "ruined spanish omelette"

        return "ruined gazpacho"
