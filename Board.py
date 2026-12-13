 # Importing the pyxel library
import pyxel
import json
# Importing the Chef class to be able to use it in the Board class
from Chef import Chef
from Station import Station



class Board:
    """This class contains a simple board"""
    def __init__(self, width: int, height: int):
        """ Method that creates the board.
        :param width: The width of the board
        :param height: The height of the board
        """

        # Setting the attributes
        self.width = width
        self.height = height

        CHEF1_STARTING_X = 88
        CHEF1_STARTING_Y = 48

        CHEF2_STARTING_X = 88
        CHEF2_STARTING_Y = 112

        self.pj1 = Chef(CHEF1_STARTING_X, CHEF1_STARTING_Y, False, "down")
        self.pj2 = Chef(CHEF2_STARTING_X, CHEF2_STARTING_Y, False, "down")
        
        self.pj1.image = (0, 0, 0, 16, 16)
        self.pj2.image = (0, 0, 16, 16, 16)

        #Setting general clock times
        FPS = 30    
        SERVICE_SECONDS = 180
        TOTAL_FRAMES = SERVICE_SECONDS * FPS
        self.__frames = TOTAL_FRAMES

        with open("config.json", "r", encoding= "utf-8-sig") as file:
            data = json.load(file)

        self.sprites = data["TILE_SPRITES"]
        self.base = data["TILE_BASE"]
        self.matrix = data["BOARD_MATRIX"]

        self.stations = []
        TILE_SIZE = 16
        SERVICE_BOARD_HEIGHT = 32
        
        for row in range(len(self.matrix)):
            station_rows = []
            self.stations.append(station_rows)
            for col in range(len(self.matrix[row])):
                station_type = self.matrix[row][col]
                x = col * TILE_SIZE
                y = SERVICE_BOARD_HEIGHT + (row * TILE_SIZE)
                sprite = self.sprites[station_type]
                if station_type in self.base:
                    base_code = self.base[station_type]
                    base_sprite = self.sprites[base_code]
                    colkey = 11
                else:
                    base_sprite = None
                    colkey = None
                station = Station(x, y , station_type, sprite, base_sprite, colkey, False) 
                station_rows.append(station)
        
        # The board will contain a Chef in the middle of it, so one of
        # the attributes of the board will be a Chef object. Note that what is
        # at the middle of the board is the top left corner of the chef.
        #self.chef = Chef(self.width // 2, self.height // 2)
        # In this init we also need to initialize pyxel
        # This instruction is used to initialize pyxel, see API for more
        # parameters
        pyxel.init(self.width, self.height, title="Pyxel game demo",
                   display_scale = 4)
        # Loading the pyxres file with the images
        pyxel.load("assets/proyecto_final_sprites.pyxres")
        # Running the game, this will call the update and draw methods in every
        # frame, see API for more
        pyxel.run(self.update, self.draw)

    # Properties and setters
    @property
    def width(self) -> int:
        return self.__width

    @property
    def height(self) -> int:
        return self.__height

    @width.setter
    def width(self, width: int):
        if not isinstance(width, int):
            raise TypeError("The width must be an integer")
        elif width < 1:
            raise ValueError("The width must be a positive integer")
        else:
            self.__width = width

    @height.setter
    def height(self, height: int):
        if not isinstance(height, int):
            raise TypeError("The height must be an integer")
        elif height < 1:
            raise ValueError("The height must be a positive integer")
        else:
            self.__height = height

    def update(self):
        """ This is the pyxel method that gets executed in every iteration of
        the game (every frame). You need to put here all the code that has to
        be executed in every frame. Now it contains only the logic to exit the
        program if a key is pressed."""
        # To exit the game
        if pyxel.btn(pyxel.KEY_Q):
            pyxel.quit()
##First chef
        if pyxel.btn(pyxel.KEY_LEFT) and pyxel.btn(pyxel.KEY_DOWN):
            self.pj1.move("left", self.width, self.height)
            self.pj1.move("down", self.width, self.height)
            self.pj1.image = (0, 112, 0, 16, 16)
        elif pyxel.btn(pyxel.KEY_LEFT) and pyxel.btn(pyxel.KEY_UP):
            self.pj1.move("left", self.width, self.height)
            self.pj1.move("up", self.width, self.height)
            self.pj1.image = (0, 80, 0, 16, 16)
        elif pyxel.btn(pyxel.KEY_RIGHT) and pyxel.btn(pyxel.KEY_UP):
            self.pj1.move("right", self.width, self.height)
            self.pj1.move("up", self.width, self.height)
            self.pj1.image = (0, 48, 0, 16, 16)
        elif pyxel.btn(pyxel.KEY_RIGHT) and pyxel.btn(pyxel.KEY_DOWN):
            self.pj1.move("right", self.width, self.height)
            self.pj1.move("down", self.width, self.height)
            self.pj1.image = (0, 16, 0, 16, 16)
        elif pyxel.btn(pyxel.KEY_UP):
            self.pj1.move("up", self.width, self.height)
            self.pj1.image = (0, 64, 0, 16, 16)
            self.pj1.looking = "up"
        elif pyxel.btn(pyxel.KEY_DOWN):
            self.pj1.move("down", self.width, self.height)
            self.pj1.image = (0, 0, 0, 16, 16)
            self.pj1.looking = "down"
        elif pyxel.btn(pyxel.KEY_RIGHT):
            self.pj1.move("right", self.width, self.height)
            self.pj1.image = (0, 32, 0, 16, 16)
        elif pyxel.btn(pyxel.KEY_LEFT):
            self.pj1.move("left", self.width, self.height)
            self.pj1.image = (0, 96, 0, 16, 16)
##Second chef
        if pyxel.btn(pyxel.KEY_A) and pyxel.btn(pyxel.KEY_S):
            self.pj2.move("left", self.width, self.height)
            self.pj2.move("down", self.width, self.height)
            self.pj2.image = (0, 112, 16, 16, 16)   
        elif pyxel.btn(pyxel.KEY_A) and pyxel.btn(pyxel.KEY_W):
            self.pj2.move("left", self.width, self.height)
            self.pj2.move("up", self.width, self.height)
            self.pj2.image = (0, 80, 16, 16, 16)     
        elif pyxel.btn(pyxel.KEY_D) and pyxel.btn(pyxel.KEY_S):
            self.pj2.move("right", self.width, self.height)
            self.pj2.move("down", self.width, self.height)
            self.pj2.image = (0, 16, 16, 16, 16)
        elif pyxel.btn(pyxel.KEY_D) and pyxel.btn(pyxel.KEY_W):
            self.pj2.move("right", self.width, self.height)
            self.pj2.move("up", self.width, self.height)
            self.pj2.image = (0, 48, 16, 16, 16)
        elif pyxel.btn(pyxel.KEY_W):
            self.pj2.move("up", self.width, self.height)
            self.pj2.image = (0, 64, 16, 16, 16)
            self.pj2.looking = "up"
        elif pyxel.btn(pyxel.KEY_S):
            self.pj2.move("down", self.width, self.height)
            self.pj2.image = (0, 0, 16, 16, 16)
            self.pj2.looking = "down"
        elif pyxel.btn(pyxel.KEY_A):
            self.pj2.move("left", self.width, self.height)
            self.pj2.image = (0, 96, 16, 16, 16)    
        elif pyxel.btn(pyxel.KEY_D):
            self.pj2.move("right", self.width, self.height)
            self.pj2.image = (0, 32, 16, 16, 16)


            
        # A text to show the position of the chef, parameters of
        # pyxel.text are (x, y, text, color)
        #pyxel.text(10, 10, f"({self.chef.x}, {self.chef.y})", 7)
        ##Actions
        if pyxel.btnp(pyxel.KEY_CTRL):
            pyxel.text(self.pj1.x - 4, self.pj1.y-8, "!", 7)
            station = self.target_station(self.pj1)
            if station != None:
                station.interaction(self.pj1)

        if pyxel.btnp(pyxel.KEY_E):
            pyxel.text(self.pj2.x - 4, self.pj2.y - 8, "!", 7)
            station = self.target_station(self.pj2)
            if station != None:
                station.interaction(self.pj2)

        #Clock counter
        if self.__frames > 0:
            self.__frames -=1
        elif self.__frames == 0:
            self.__frames = 0



    def draw(self):
        """This is the pyxel method that gets executed in every iteration of
        the game (every frame). You need to put here all the code to draw the
        sprites of the game.
        """
        # Erasing the previous screen
        pyxel.cls(0)
        # Drawing the chef. Parameters of pyxel.blt are (x, y, sprite_tuple)
        # The * is used to unpack the sprite tuple

        ##Layout
        #General clock
        pyxel.blt(176, 0, 0, 0, 96, 16, 16, colkey= 11)
        total_seconds = self.__frames // 30
        seconds = total_seconds % 60
        minutes = total_seconds // 60
        pyxel.text(155, 6, f"{minutes:02d}:{seconds:02d}", 7)

        ##Kitchen
        for row in self.stations:
            for station in row:
                station.draw()


        pyxel.blt(self.pj1.x, self.pj1.y, *self.pj1.image, colkey=11)
        pyxel.blt(self.pj2.x, self.pj2.y, *self.pj2.image, colkey=11)


        #CARRYING DISHES
        if self.pj1.has_dish == True:
            pyxel.blt(self.pj1.x, self.pj1.y - 6, *(0, 0, 48, 16, 16), colkey= 11) 
        if self.pj2.has_dish == True:
            pyxel.blt(self.pj2.x, self.pj2.y - 6, *(0, 0, 48, 16, 16), colkey= 11)   

    def target_station(self, chef):
        """
        This method will be used to set the station the chef is lloking at
        """
        target_x = chef.x + 8
        target_y = chef.y + 8

        if chef.looking == "up":
            target_y -= 16
        else:
            target_y += 16

        col = target_x // 16
        row = (target_y - 32)//16
        if 0 <= row < len(self.stations) and 0 <= col < len(self.stations[0]):
            return self.stations[row][col]
        else: 
            return None
