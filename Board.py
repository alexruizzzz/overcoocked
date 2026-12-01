 # Importing the pyxel library
import pyxel
# Importing the Chef class to be able to use it in the Board class
from chef import Chef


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

        self.pj1 = Chef(CHEF1_STARTING_X, CHEF1_STARTING_Y)
        self.pj2 = Chef(CHEF2_STARTING_X, CHEF2_STARTING_Y)
        
        self.pj1.image = (0, 0, 0, 16, 16)
        self.pj2.image = (0, 0, 16, 16, 16)

        self.floor = (0, 0, 64, 16, 16)
        self.table = (0, 16, 64, 16, 16)
        self.wall = (0, 32, 64, 16, 16)
        self.wall2 = (0, 48, 64, 16, 16)
        self.bin = (0, 64, 64, 16, 16)
        self.sink = (0, 208, 64, 16, 16)
        self.blender = (0, 0, 80, 16, 16)
        self.bell = (0, 80, 64, 16, 16)
        self.knife = (0, 96, 64, 16, 16)
        self.pan = (0, 64, 80, 16, 16)
        self.pile_dishes = (0, 112, 64, 16, 16)
        self.timer = (0, 0, 96, 16, 16)
        self.tomatoe_board = (0, 128, 64, 16, 16)
        self.potato_board = (0, 144, 64, 16, 16)
        self.onion_board = (0, 160, 64, 16, 16)
        self.chorizo_board = (0, 176, 64, 16, 16)
        self.egg_board = (0, 192, 64, 16, 16)

        self.__frames = 0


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
        elif pyxel.btn(pyxel.KEY_DOWN):
            self.pj1.move("down", self.width, self.height)
            self.pj1.image = (0, 0, 0, 16, 16)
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
        elif pyxel.btn(pyxel.KEY_S):
            self.pj2.move("down", self.width, self.height)
            self.pj2.image = (0, 0, 16, 16, 16)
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
        if pyxel.btn(pyxel.KEY_CTRL):
            pyxel.text(self.pj1.x - 4, self.pj1.y-8, "Action", 7)

        if pyxel.btn(pyxel.KEY_E):
            pyxel.text(self.pj2.x - 4, self.pj2.y - 8, "Action", 7)

        self.__frames += 1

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
        pyxel.blt(176, 0, *self.timer, colkey= 11)
        total_seconds = self.__frames // 30
        seconds = total_seconds % 60
        minutes = total_seconds // 60
        pyxel.text(155, 6, f"{minutes:02d}:{seconds:02d}", 7)
        ##Floor drawing
        for row in range(2, 5):
            for col in range(12):
                pyxel.blt(col * 16, 16 + 16*row, *self.floor)
        for row in range(6, 9):
            for col in range(12):
                pyxel.blt(col * 16, 16 + 16*row, *self.floor)
        ##Middle row
        for row in range (5, 6):
            for col in range(0, 12, 2):
                pyxel.blt(col * 16, 16 + 16*row, *self.wall)
        for row in range (5, 6):
            for col in range(1, 12, 2):
                pyxel.blt(col * 16, 16 + 16*row, *self.table)
        for row in range (5, 6):
            for col in range(6, 7):
                pyxel.blt(col * 16, 16 + 16*row, *self.bin, colkey=11)
        for row in range (5, 6):
            for col in range(11, 12):
                pyxel.blt(col * 16, 16 + 16*row, *self.sink)
        ##Up row
        pyxel.blt(0, 32, *self.onion_board)
        pyxel.blt(16, 32, *self.egg_board)
        pyxel.blt(32, 32, *self.chorizo_board)      
        pyxel.blt(64, 32, *self.knife)
        pyxel.blt(96, 32, *self.blender)
        pyxel.blt(176, 32, *self.bell)
        for row in range (1, 2):
            for col in range(3, 11):
                pyxel.blt(col * 16, 16 + 16*row, *self.table)
        pyxel.blt(0, 32, *self.onion_board)
        pyxel.blt(16, 32, *self.egg_board)
        pyxel.blt(32, 32, *self.chorizo_board)      
        pyxel.blt(64, 32, *self.knife)
        pyxel.blt(96, 32, *self.blender, colkey=11)
        pyxel.blt(176, 32, *self.bell)        
        #Lower row
        for row in range  (9, 10):
            for col in range(2, 5):
                pyxel.blt(col * 16, 16 + 16*row, *self.table)
        for row in range  (9, 10):
            for col in range(6, 12):
                pyxel.blt(col * 16, 16 + 16*row, *self.table)
        pyxel.blt(0, 160, *self.tomatoe_board)
        pyxel.blt(16, 160, *self.potato_board)
        pyxel.blt(80, 160, *self.knife)
        pyxel.blt(112, 160, *self.pan, colkey=11)
        pyxel.blt(144, 160, *self.pile_dishes)


        pyxel.blt(self.pj1.x, self.pj1.y, *self.pj1.image, colkey=11)
        pyxel.blt(self.pj2.x, self.pj2.y, *self.pj2.image, colkey=11)
        


        pyxel.blt(self.pj1.x, self.pj1.y, *self.pj1.image, colkey=11)
        pyxel.blt(self.pj2.x, self.pj2.y, *self.pj2.image, colkey=11)
