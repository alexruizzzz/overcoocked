import pyxel
import json
from Chef import Chef
from Station import Station
with open("config.json", "r", encoding="utf-8-sig") as file:
    data = json.load(file)

class Board:
    """Manages the game loop, kitchen stations, player controls, and screen rendering."""

    def __init__(self, width: int, height: int) -> None:
        # Initialize board dimensions and both chefs in their respective kitchen zones
        self.width = width
        self.height = height

        # Chef 1 starts in the top kitchen (rows 1-3); Chef 2 in the bottom kitchen (rows 5-7)
        self.pj1 = Chef(88, 48, 1, "down", (0, 0, 0, 16, 16))
        self.pj2 = Chef(88, 112, 2, "down", (0, 0, 16, 16, 16))

        self.__pj1_feedback = 0
        self.__pj2_feedback = 0

        FPS = 30    
        SERVICE_SECONDS = 180
        TOTAL_FRAMES = SERVICE_SECONDS * FPS
        self.__frames = TOTAL_FRAMES

        self.__game_over = False

        self.__failure_counter = 0
        self.MAX_failures = 3

        # Load map layout and sprite definitions from config.json
        self.sprites = data["TILE_SPRITES"]
        self.base = data["TILE_BASE"]
        self.matrix = data["BOARD_MATRIX"]
        self.stations = self._build_stations(data["TILE_SIZE"], data["BOARD_OFFSET_Y"])

        # Initialize Pyxel window, load sprite bank, and start the game loop
        pyxel.init(self.width, self.height, title="Service Rush", display_scale=4)
        pyxel.load("assets/proyecto_final_sprites.pyxres")
        pyxel.run(self.update, self.draw)

    @property
    def width(self) -> int:
        return self.__width

    @width.setter
    def width(self, width: int) -> None:
        if not isinstance(width, int) or width < 1:
            raise ValueError("The width must be a positive integer")
        self.__width = width

    @property
    def height(self) -> int:
        return self.__height

    @height.setter
    def height(self, height: int) -> None:
        if not isinstance(height, int) or height < 1:
            raise ValueError("The height must be a positive integer")
        self.__height = height

    def _build_stations(self, tile_size: int, offset_y: int) -> list[list[Station]]:
        """Creates the 2D grid of Station objects from BOARD_MATRIX."""
        stations = []
        for row in range(len(self.matrix)):
            station_row = []
            for col in range(len(self.matrix[row])):
                station_type = self.matrix[row][col]
                x = col * tile_size
                y = offset_y + (row * tile_size)
                sprite = self.sprites[station_type]
                base_sprite = self.sprites[self.base[station_type]] if station_type in self.base else None
                colkey = 11 if station_type in self.base else None
                station_row.append(Station(x, y, station_type, sprite, base_sprite, colkey, None))
            stations.append(station_row)
        return stations

    def update(self) -> None:
        """Runs every frame to handle exit, chef movement, interactions, and frame counter."""
        if pyxel.btn(pyxel.KEY_Q):
            pyxel.quit()

        self._update_chef1_movement()
        self._update_chef2_movement()
        self._handle_actions()

        if self.__pj1_feedback > 0:
            self.__pj1_feedback -= 1
        if self.__pj2_feedback > 0:
            self.__pj2_feedback -= 1
        
        #Clock counter
        if self.__frames > 0:
            self.__frames -=1
        else:
            self.__frames = 0
            self.__game_over = True

        ##Ending the game (stop updating)
        if self.__game_over == True:
            return
    
    def _update_chef1_movement(self) -> None:
        """Handles WASD movement and 4-direction orientation for Chef 1 (top kitchen)."""
        if pyxel.btn(pyxel.KEY_A) and pyxel.btn(pyxel.KEY_S):
            self.pj1.move("left", self.width, self.height)
            self.pj1.move("down", self.width, self.height)
            self.pj1.image = (0, 112, 0, 16, 16)
            self.pj1.looking = "down"
        elif pyxel.btn(pyxel.KEY_A) and pyxel.btn(pyxel.KEY_W):
            self.pj1.move("left", self.width, self.height)
            self.pj1.move("up", self.width, self.height)
            self.pj1.image = (0, 80, 0, 16, 16)
            self.pj1.looking = "up"
        elif pyxel.btn(pyxel.KEY_D) and pyxel.btn(pyxel.KEY_W):
            self.pj1.move("right", self.width, self.height)
            self.pj1.move("up", self.width, self.height)
            self.pj1.image = (0, 48, 0, 16, 16)
            self.pj1.looking = "up"
        elif pyxel.btn(pyxel.KEY_D) and pyxel.btn(pyxel.KEY_S):
            self.pj1.move("right", self.width, self.height)
            self.pj1.move("down", self.width, self.height)
            self.pj1.image = (0, 16, 0, 16, 16)
            self.pj1.looking = "down"
        elif pyxel.btn(pyxel.KEY_W):
            self.pj1.move("up", self.width, self.height)
            self.pj1.image = (0, 64, 0, 16, 16)
            self.pj1.looking = "up"
        elif pyxel.btn(pyxel.KEY_S):
            self.pj1.move("down", self.width, self.height)
            self.pj1.image = (0, 0, 0, 16, 16)
            self.pj1.looking = "down"
        elif pyxel.btn(pyxel.KEY_D):
            self.pj1.move("right", self.width, self.height)
            self.pj1.image = (0, 32, 0, 16, 16)
            self.pj1.looking = "right"
        elif pyxel.btn(pyxel.KEY_A):
            self.pj1.move("left", self.width, self.height)
            self.pj1.image = (0, 96, 0, 16, 16)
            self.pj1.looking = "left"

    def _update_chef2_movement(self) -> None:
        """Handles Arrow-key movement and 4-direction orientation for Chef 2 (bottom kitchen)."""
        if pyxel.btn(pyxel.KEY_LEFT) and pyxel.btn(pyxel.KEY_DOWN):
            self.pj2.move("left", self.width, self.height)
            self.pj2.move("down", self.width, self.height)
            self.pj2.image = (0, 112, 16, 16, 16)
            self.pj2.looking = "down"
        elif pyxel.btn(pyxel.KEY_LEFT) and pyxel.btn(pyxel.KEY_UP):
            self.pj2.move("left", self.width, self.height)
            self.pj2.move("up", self.width, self.height)
            self.pj2.image = (0, 80, 16, 16, 16)
            self.pj2.looking = "up"
        elif pyxel.btn(pyxel.KEY_RIGHT) and pyxel.btn(pyxel.KEY_UP):
            self.pj2.move("right", self.width, self.height)
            self.pj2.move("up", self.width, self.height)
            self.pj2.image = (0, 48, 16, 16, 16)
            self.pj2.looking = "up"
        elif pyxel.btn(pyxel.KEY_RIGHT) and pyxel.btn(pyxel.KEY_DOWN):
            self.pj2.move("right", self.width, self.height)
            self.pj2.move("down", self.width, self.height)
            self.pj2.image = (0, 16, 16, 16, 16)
            self.pj2.looking = "down"
        elif pyxel.btn(pyxel.KEY_UP):
            self.pj2.move("up", self.width, self.height)
            self.pj2.image = (0, 64, 16, 16, 16)
            self.pj2.looking = "up"
        elif pyxel.btn(pyxel.KEY_DOWN):
            self.pj2.move("down", self.width, self.height)
            self.pj2.image = (0, 0, 16, 16, 16)
            self.pj2.looking = "down"
        elif pyxel.btn(pyxel.KEY_RIGHT):
            self.pj2.move("right", self.width, self.height)
            self.pj2.image = (0, 32, 16, 16, 16)
            self.pj2.looking = "right"
        elif pyxel.btn(pyxel.KEY_LEFT):
            self.pj2.move("left", self.width, self.height)
            self.pj2.image = (0, 96, 16, 16, 16)
            self.pj2.looking = "left"

    def _handle_actions(self) -> None:
        """Triggers contextual station interactions when Left Shift (Chef 1) or Right Shift (Chef 2) is pressed."""
        if pyxel.btnp(pyxel.KEY_LSHIFT):
            self.__pj1_feedback = 8
            station = self.target_station(self.pj1)
            if station is not None:
                station.interaction(self.pj1)

        if pyxel.btnp(pyxel.KEY_RSHIFT):
            self.__pj2_feedback = 8
            station = self.target_station(self.pj2)
            if station is not None:
                station.interaction(self.pj2)

    def draw(self) -> None:
        """Renders the top HUD bar, kitchen stations, both chefs, and carried plates/ingredients."""
        pyxel.cls(0)

        # Top scoreboard timer display
        #General clock
        pyxel.blt(176, 0, 0, 0, 96, 16, 16, colkey= 11)
        total_seconds = self.__frames // 30
        seconds = total_seconds % 60
        minutes = total_seconds // 60
        pyxel.text(155, 6, f"{minutes:02d}:{seconds:02d}", 7)

        #Failure crosses
        for i in range (self.MAX_failures):
            pyxel.blt(144+ i *16, 16, * data["FAILURE_OFF"], colkey= 11)

        # Draw all kitchen tiles and any plates placed on them
        for row in self.stations:
            for station in row:
                station.draw()

        # Draw both chefs and their carried items
        self._draw_chef_with_item(self.pj1, self.__pj1_feedback)
        self._draw_chef_with_item(self.pj2, self.__pj2_feedback)

    def _draw_chef_with_item(self, chef: Chef, feedback_timer: int) -> None:
        """Draws a chef sprite, their carried dish/ingredients, and action indicator."""
        pyxel.blt(chef.x, chef.y, *chef.image, colkey=11)
        if feedback_timer > 0:
            pyxel.text(chef.x - 4, chef.y - 8, "!", 7)

        if chef.dish is not None:
            if chef.dish.name == "":
                # Draw empty plate base and stack raw or chopped ingredients on top
                pyxel.blt(chef.x, chef.y - 6, *(0, 0, 48, 16, 16), colkey=11)
                for idx, ingredient in enumerate(chef.dish.ingredients):
                    pyxel.blt(chef.x, chef.y - 8 - (idx * 2), *ingredient.image, colkey=11)
            else:
                # Draw the finished or ruined plated dish sprite directly
                pyxel.blt(chef.x, chef.y - 6, *chef.dish.image, colkey=11)

    def target_station(self, chef: Chef):
        """Returns the Station directly in front of the chef based on their 4-way facing direction."""
        target_x = chef.x + 8
        target_y = chef.y + 8

        if chef.looking == "up":
            target_y -= 16
        elif chef.looking == "down":
            target_y += 16
        elif chef.looking == "left":
            target_x -= 16
        elif chef.looking == "right":
            target_x += 16

        col = target_x // 16
        row = (target_y - 32) // 16
        if 0 <= row < len(self.stations) and 0 <= col < len(self.stations[0]):
            return self.stations[row][col]
        return None


