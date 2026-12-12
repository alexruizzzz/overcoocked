import random
import pyxel
# Importamos la matriz del mapa, el tamaño de cada casilla (16x16)
# y el desplazamiento vertical (32px) que ocupa la barra superior del temporizador
import json

with open("config.json", "r", encoding="utf-8") as f:
    CONFIG = json.load(f)

BOARD_MATRIX = CONFIG["BOARD_MATRIX"]
TILE_SIZE = CONFIG["TILE_SIZE"]
BOARD_OFFSET_Y = CONFIG["BOARD_OFFSET_Y"]

class Chef:
    """ A first version of the Chef class for the final project. It just
    contains properties and setters. It may or not have a dish """
    def __init__(self, x: int, y: int, has_dish: bool, looking: str, image: tuple = (0, 0, 0, 16, 16)):
        """ Init method of the class
        :param x: the x of the chef
        :param y: the y of the chef
        """
        self.x = x
        self.y = y
        self.has_dish = has_dish
        self.image = image
        self.looking = looking


        # The initial sprite will be always the same, so no parameter is needed
        # In Pyxel the image is a tuple with the coordinates of the image in
        # the image bank.
        # The tuple is (image_bank, starting_x, starting_y, horizontal_size,
        # vertical_size)
        # It would be a good idea to make the sprite read-only, we will see how
        # to do it in next lectures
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

    @property
    def looking(self) -> str:
        return self.__looking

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

    @looking.setter
    def looking(self, looking: str):
        chef_look = ["down", "up"]
        if not isinstance(looking, str):
            raise TypeError("looking must be a str")
        elif looking not in chef_look:
            raise ValueError("looking must be inside chef_look")
        else:
            self.__looking = looking


    def _is_walkable(self, px: int, py: int) -> bool:
        """Comprueba si un punto concreto en píxeles (px, py) cae sobre suelo caminable '.'."""
        # Convertimos las coordenadas de píxeles de la pantalla a columna y fila de BOARD_MATRIX.
        # Restamos BOARD_OFFSET_Y a 'py' porque la cocina empieza a dibujarse en y = 32, no en y = 0.
        col = px // TILE_SIZE
        row = (py - BOARD_OFFSET_Y) // TILE_SIZE

        # Si el punto se sale de los límites de la matriz, no se puede caminar por ahí
        if row < 0 or row >= len(BOARD_MATRIX) or col < 0 or col >= len(BOARD_MATRIX[0]):
            return False

        # Devuelve True solo si la casilla es suelo libre ("."); cualquier encimera o pared da False
        return BOARD_MATRIX[row][col] == "."

    def _can_move_to(self, x: int, y: int, margin: int = 2) -> bool:
        """Comprueba si el chef cabe en la posición (x, y) revisando las 4 esquinas de su hitbox."""
        # Sacamos el ancho y alto del sprite del chef (16x16) de su tupla de imagen
        w = self.image[3]
        h = self.image[4]

        # Calculamos los 4 bordes de la hitbox.
        # Usamos 'margin' para encoger un poco la caja de colisión y que el chef no se atasque
        # con los bordes al pasar rozando una encimera.
        left   = x + margin
        right  = x + w - 1 - margin
        top    = y + margin
        bottom = y + h - 1 - margin

        # Solo puede moverse si las 4 esquinas de su cuerpo caen en casillas caminables
        return (
            self._is_walkable(left, top) and
            self._is_walkable(right, top) and
            self._is_walkable(left, bottom) and
            self._is_walkable(right, bottom)
        )

    def move(self, direction: str, board_x_size: int, board_y_size: int):
        """
        This is an example of how to move the chef horizontally. No obstacles
        in the board are considered.
        :param direction: a string which can be 'left' or 'right'
        :param board_x_size: the horizontal size of the board, to check the
         limits
        """
        # Validaciones de tipos y valores de los parámetros
        DIRECTIONS = ("left", "right", "up", "down")
        if not isinstance(direction, str):
            raise TypeError("The direction must be a string")
        elif not isinstance(board_x_size, int):
            raise TypeError("The board_x_size must be an integer")
        elif board_x_size < 1:
            raise ValueError("The board_x_size must be a positive integer")
        elif direction.lower() not in DIRECTIONS:
            raise ValueError("The direction must be 'left', 'right', 'up' or 'down'")
        elif not isinstance(board_y_size, int):
            raise TypeError("The board_y_size must be an integer")
        elif board_y_size < 1:
            raise ValueError("The board_y_size must be a positive integer")

        direction = direction.lower()

        # Guardamos la posición actual en variables temporales para probar el movimiento
        # antes de modificar self.x y self.y de verdad
        new_x, new_y = self.x, self.y

        # Calculamos cuál sería la siguiente posición según la dirección (sin salir de la ventana)
        if direction == "right" and self.x + self.image[3] < board_x_size:
            new_x += 1
        elif direction == "left" and self.x > 0:
            new_x -= 1
        elif direction == "down" and self.y + self.image[4] < board_y_size:
            new_y += 1
        elif direction == "up" and self.y > 0:
            new_y -= 1

        # Si la nueva posición no choca con ninguna encimera ni pared, aplicamos el movimiento
        if self._can_move_to(new_x, new_y):
            self.x = new_x
            self.y = new_y
