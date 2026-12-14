import json
from Dish import Dish

class Chef:
    """Represents a chef controlled by a player, including position, facing direction, and held dish."""

    def __init__(self, x: int, y: int, chef_id: int, looking: str, image: tuple = (0, 0, 0, 16, 16)) -> None:
        """
        :param x: The x coordinate of the chef
        :param y: The y coordinate of the chef
        :param chef_id: Either chef1 or chef2
        :param looking: The direction the chef is looking
        :param image: The sprite of the chef
        """
        self.x = x
        self.y = y
        self.chef_id = chef_id
        self.dish = None
        self.image = image
        self.looking = looking

        # Load board constants from config.json to handle tile-based collision checks
        with open("config.json", "r", encoding="utf-8-sig") as f:
            data = json.load(f)

        self.__board_matrix = data["BOARD_MATRIX"]
        self.__tile_size = data["TILE_SIZE"]
        self.__board_offset_y = data["BOARD_OFFSET_Y"]

    @property
    def x(self) -> int:
        return self.__x

    @x.setter
    def x(self, x: int) -> None:
        if not isinstance(x, int):
            raise TypeError("The x position must be an int")
        elif x < 0:
            raise ValueError("The x cannot be negative")
        self.__x = x

    @property
    def y(self) -> int:
        return self.__y

    @y.setter
    def y(self, y: int) -> None:
        if not isinstance(y, int):
            raise TypeError("The y position must be an int")
        elif y < 0:
            raise ValueError("The y cannot be negative")
        self.__y = y

    @property
    def chef_id(self) -> int:
        return self.__chef_id

    @chef_id.setter
    def chef_id(self, chef_id: int) -> None:
        if chef_id not in (1, 2):
            raise ValueError("chef_id must be 1 or 2")
        self.__chef_id = chef_id

    @property
    def image(self) -> tuple:
        return self.__image

    @image.setter
    def image(self, image: tuple) -> None:
        if not isinstance(image, tuple) or len(image) != 5:
            raise ValueError("The image must be a tuple with 5 elements")
        self.__image = image

    @property
    def dish(self):
        return self.__dish

    @dish.setter
    def dish(self, dish) -> None:
        if dish is not None and not isinstance(dish, Dish):
            raise TypeError("dish must be a Dish instance or None")
        self.__dish = dish

    @property
    def has_dish(self) -> bool:
        """Convenience property returning True when the chef is holding a plate."""
        return self.__dish is not None

    @property
    def looking(self) -> str:
        return self.__looking

    @looking.setter
    def looking(self, looking: str) -> None:
        # Support all four cardinal directions so the chef can interact with any adjacent tile
        valid_directions = ("down", "up", "left", "right")
        if not isinstance(looking, str):
            raise TypeError("looking must be a str")
        elif looking not in valid_directions:
            raise ValueError(f"looking must be one of {valid_directions}")
        self.__looking = looking

    def _is_walkable(self, px: int, py: int) -> bool:
        """Checks whether a pixel coordinate (px, py) falls on a walkable floor tile '.'."""
        col = px // self.__tile_size
        row = (py - self.__board_offset_y) // self.__tile_size
        if row < 0 or row >= len(self.__board_matrix) or col < 0 or col >= len(self.__board_matrix[0]):
            return False
        return self.__board_matrix[row][col] == "."

    def _can_move_to(self, x: int, y: int, margin: int = 2) -> bool:
        """Checks if the 4 corners of the chef hitbox fit inside walkable floor tiles."""
        w = self.image[3]
        h = self.image[4]
        left = x + margin
        right = x + w - 1 - margin
        top = y + margin
        bottom = y + h - 1 - margin
        return (
            self._is_walkable(left, top)
            and self._is_walkable(right, top)
            and self._is_walkable(left, bottom)
            and self._is_walkable(right, bottom)
        )

    def move(self, direction: str, board_x_size: int, board_y_size: int) -> None:
        """Moves the chef by 1 pixel in the given direction if the target tile is walkable."""
        valid_directions = ("left", "right", "up", "down")
        if not isinstance(direction, str) or direction.lower() not in valid_directions:
            raise ValueError("Direction must be 'left', 'right', 'up' or 'down'")

        direction = direction.lower()
        new_x, new_y = self.x, self.y

        # Compute candidate position within screen boundaries
        if direction == "right" and self.x + self.image[3] < board_x_size:
            new_x += 1
        elif direction == "left" and self.x > 0:
            new_x -= 1
        elif direction == "down" and self.y + self.image[4] < board_y_size:
            new_y += 1
        elif direction == "up" and self.y > 0:
            new_y -= 1

        # Apply movement only when there is no collision with counters or walls
        if self._can_move_to(new_x, new_y):
            self.x = new_x
            self.y = new_y
