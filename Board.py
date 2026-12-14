import pyxel
import json
from Chef import Chef
from Station import Station
from Order import Order

class Board:
    """Manages the game loop, kitchen stations, player controls, and screen rendering."""

    def __init__(self, width: int, height: int) -> None:
        """
        : param width: stablish the width of the board and the chefs
        : param height: stablish the heigh of the board and the chefs
        """
        self.width = width
        self.height = height
 
        # Load map layout and sprites from config.json
        with open("config.json", "r", encoding="utf-8-sig") as file:
            data = json.load(file)
        self.__sprites = data["TILE_SPRITES"]
        self.__base = data["TILE_BASE"]
        self.__matrix = data["BOARD_MATRIX"]
        self.__stations = self._build_stations(data["TILE_SIZE"], data["BOARD_OFFSET_Y"])
        self.__failure_on = data["FAILURE_ON"]
        self.__failure_off = data["FAILURE_OFF"]
        self.__chef1_sprite = data["CHEF1"]
        self.__chef2_sprite = data["CHEF2"]
        self.__dishes = data["DISHES"]

        # Chef 1 starts in the top kitchen (rows 1-3); Chef 2 in the bottom kitchen (rows 5-7)
        self.__pj1 = Chef(88, 48, 1, "down", tuple(self.__chef1_sprite["down"]))
        self.__pj2 = Chef(88, 112, 2, "down", tuple(self.__chef2_sprite["down"]))

        ## Stablishment of variables and constants
        # Frame counters for diplaying a "!" when action keys are pressed
        self.__pj1_feedback = 0
        self.__pj2_feedback = 0

        # Level time worked out throug frames
        self.__fps = FPS = 30    
        SERVICE_SECONDS = 180
        self.__total_frames = TOTAL_FRAMES = SERVICE_SECONDS * FPS
        self.__frames = TOTAL_FRAMES

        self.__game_over = False # Will turn true when the game is over
        self.__end_service = False # Will turn true when a level is over

        self.__failure_counter = 0 # Count the number of fails
        self.MAX_FAILURES = 3 # When reached the game is over

        self.__level = 1 # Starts at level 1
        self.MAX_ORDERS = 3 # Max orders on screen
        self.orders: list[Order] = [] # Create a list with the orders on screen
        self._new_level_orders() 

        # Starts with a score of 0 and a combo of 0
        self.__score = 0
        self.__combo = 0

        # Initialize Pyxel window, load sprite bank, music and start the game loop
        pyxel.init(self.width, self.height, title="Service Rush", display_scale=4)
        pyxel.load("assets/proyecto_final_sprites.pyxres")
        pyxel.sounds[0].pcm("assets/soundtrack.ogg")
        pyxel.sounds[1].pcm("assets/cut.ogg")
        pyxel.sounds[2].pcm("assets/pan.ogg")
        pyxel.sounds[3].pcm("assets/right_order.ogg")
        pyxel.sounds[4].pcm("assets/fail.ogg")
        pyxel.sounds[5].pcm("assets/bin.ogg")
        pyxel.play(0, 0, loop=True) # Starts general soundtrack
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
        for row in range(len(self.__matrix)):
            station_row = []
            for col in range(len(self.__matrix[row])):
                # Takes from config.json the sprites and order of each station and appends it to a stations list
                station_type = self.__matrix[row][col]
                x = col * tile_size
                y = offset_y + (row * tile_size)
                sprite = self.__sprites[station_type]
                base_sprite = self.__sprites[self.__base[station_type]] if station_type in self.__base else None
                colkey = 11 if station_type in self.__base else None
                station_row.append(Station(x, y, station_type, sprite, base_sprite, colkey, None))
            stations.append(station_row)
        return stations

    def update(self) -> None:
        """Runs every frame to handle exit, game over, end of a level,
          chef movement, interactions, and frame counter."""
        if pyxel.btn(pyxel.KEY_Q):
            pyxel.quit()

        ##Ending the game (stop updating)
        if self.__game_over == True:
            pyxel.stop()
            return

        ##End of a level and start of the next one
        if self.__end_service == True:
            if pyxel.btn(pyxel.KEY_SPACE):
                self._start_level()
            return

        #Clock counter
        if self.__frames > 0:
            self.__frames -=1
        else:
            self.__frames = 0
            self.__end_service = True

        self._update_chef1_movement()
        self._update_chef2_movement()
        self._handle_actions()
        self._update_orders()

        # Returns to 0 in order to print "!" during less than a second
        if self.__pj1_feedback > 0:
            self.__pj1_feedback -= 1
        if self.__pj2_feedback > 0:
            self.__pj2_feedback -= 1
        
    
    def _update_chef1_movement(self) -> None:
        """Handles WASD movement and 4-direction orientation for Chef 1 (top kitchen),
        as well as the direction the chef is looking at."""
        if pyxel.btn(pyxel.KEY_A) and pyxel.btn(pyxel.KEY_S):
            self.__pj1.move("left", self.width, self.height)
            self.__pj1.move("down", self.width, self.height)
            self.__pj1.image = tuple(self.__chef1_sprite["down_left"])
            self.__pj1.looking = "down"
        elif pyxel.btn(pyxel.KEY_A) and pyxel.btn(pyxel.KEY_W):
            self.__pj1.move("left", self.width, self.height)
            self.__pj1.move("up", self.width, self.height)
            self.__pj1.image = tuple(self.__chef1_sprite["up_left"])
            self.__pj1.looking = "up"
        elif pyxel.btn(pyxel.KEY_D) and pyxel.btn(pyxel.KEY_W):
            self.__pj1.move("right", self.width, self.height)
            self.__pj1.move("up", self.width, self.height)
            self.__pj1.image = tuple(self.__chef1_sprite["up_right"])
            self.__pj1.looking = "up"
        elif pyxel.btn(pyxel.KEY_D) and pyxel.btn(pyxel.KEY_S):
            self.__pj1.move("right", self.width, self.height)
            self.__pj1.move("down", self.width, self.height)
            self.__pj1.image = tuple(self.__chef1_sprite["down_right"])
            self.__pj1.looking = "down"
        elif pyxel.btn(pyxel.KEY_W):
            self.__pj1.move("up", self.width, self.height)
            self.__pj1.image = tuple(self.__chef1_sprite["up"])
            self.__pj1.looking = "up"
        elif pyxel.btn(pyxel.KEY_S):
            self.__pj1.move("down", self.width, self.height)
            self.__pj1.image = tuple(self.__chef1_sprite["down"])
            self.__pj1.looking = "down"
        elif pyxel.btn(pyxel.KEY_D):
            self.__pj1.move("right", self.width, self.height)
            self.__pj1.image = tuple(self.__chef1_sprite["right"])
            self.__pj1.looking = "right"
        elif pyxel.btn(pyxel.KEY_A):
            self.__pj1.move("left", self.width, self.height)
            self.__pj1.image = tuple(self.__chef1_sprite["left"])
            self.__pj1.looking = "left"

    def _update_chef2_movement(self) -> None:
        """Handles Arrow-key movement and 4-direction orientation for Chef 2 (bottom kitchen),
        as well as the direction the chef is looking at."""
        if pyxel.btn(pyxel.KEY_LEFT) and pyxel.btn(pyxel.KEY_DOWN):
            self.__pj2.move("left", self.width, self.height)
            self.__pj2.move("down", self.width, self.height)
            self.__pj2.image = tuple(self.__chef2_sprite["down_left"])
            self.__pj2.looking = "down"
        elif pyxel.btn(pyxel.KEY_LEFT) and pyxel.btn(pyxel.KEY_UP):
            self.__pj2.move("left", self.width, self.height)
            self.__pj2.move("up", self.width, self.height)
            self.__pj2.image = tuple(self.__chef2_sprite["up_left"])
            self.__pj2.looking = "up"
        elif pyxel.btn(pyxel.KEY_RIGHT) and pyxel.btn(pyxel.KEY_UP):
            self.__pj2.move("right", self.width, self.height)
            self.__pj2.move("up", self.width, self.height)
            self.__pj2.image = tuple(self.__chef2_sprite["up_right"])
            self.__pj2.looking = "up"
        elif pyxel.btn(pyxel.KEY_RIGHT) and pyxel.btn(pyxel.KEY_DOWN):
            self.__pj2.move("right", self.width, self.height)
            self.__pj2.move("down", self.width, self.height)
            self.__pj2.image = tuple(self.__chef2_sprite["down_right"])
            self.__pj2.looking = "down"
        elif pyxel.btn(pyxel.KEY_UP):
            self.__pj2.move("up", self.width, self.height)
            self.__pj2.image = tuple(self.__chef2_sprite["up"])
            self.__pj2.looking = "up"
        elif pyxel.btn(pyxel.KEY_DOWN):
            self.__pj2.move("down", self.width, self.height)
            self.__pj2.image = tuple(self.__chef2_sprite["down"])
            self.__pj2.looking = "down"
        elif pyxel.btn(pyxel.KEY_RIGHT):
            self.__pj2.move("right", self.width, self.height)
            self.__pj2.image = tuple(self.__chef2_sprite["right"])
            self.__pj2.looking = "right"
        elif pyxel.btn(pyxel.KEY_LEFT):
            self.__pj2.move("left", self.width, self.height)
            self.__pj2.image = tuple(self.__chef2_sprite["left"])
            self.__pj2.looking = "left"

    def _handle_actions(self) -> None:
        """Apply station interactions when Left Shift (Chef 1) or Right Shift (Chef 2) is pressed."""
        if pyxel.btnp(pyxel.KEY_LSHIFT):
            self.__pj1_feedback = 8 # Amount of time "!" will be shown
            station = self.target_station(self.__pj1) # Stablish the station the chef is looking at
            if station is not None:
                result = station.interaction(self.__pj1, self.orders)
                self._interact_serve_result(result)

        if pyxel.btnp(pyxel.KEY_RSHIFT):
            self.__pj2_feedback = 8
            station = self.target_station(self.__pj2)
            if station is not None:
                result = station.interaction(self.__pj2, self.orders)
                self._interact_serve_result(result)

    def _interact_serve_result(self, result) -> None:
        """Update the score from orders delivered"""
        if result is False:
            pyxel.play(1, 4) # Plays fail sound
            self.__failure_counter += 1 # Add a fail to the counter
            self.__combo = 0 # Turns the combo back to 0
            if self.__failure_counter >= self.MAX_FAILURES:
                self.__game_over = True # End the game when 3 failures are reached
        elif result:
            pyxel.play(1, 3) # Plays right order sound
            self.__combo += 1 # Add +1 to the combo
            extra_pts = (self.__combo - 1)*2 # Stablish the extra points from the combo
            self.__score += result + extra_pts # Sum app all the points obtained

    def _update_orders(self) -> None:
        """Spawns new random orders and counts down active ones.
            Create new orders when there is no one active or if below 3 after a timer
            Creates the next order on a level after some time"""
        if self.__level_orders > 0:
            if self.__order_spawn_timer > 0:
                self.__order_spawn_timer -= 1
            if self.__order_spawn_timer <= 0 and len(self.orders) < self.MAX_ORDERS:
                self.orders.append(Order())
                self.__level_orders -= 1
                self.__order_spawn_timer = self.__spawn_delay

        # Update active orders and count a failure if any timer expires
        for order in self.orders[:]:
            order.update()
            if order.order_expired():
                # Remove an order when its time runs out and triggers the same things as if an incorrect order was delivered
                self.orders.remove(order)
                pyxel.play(1, 4)
                self.__failure_counter += 1
                self.__combo = 0
                self.__score += order.fail
                if self.__score <0:
                    self.__score = 0 # Score cant be negative
                if self.__failure_counter >= self.MAX_FAILURES:
                    self.__game_over = True

        # End the level when no more orders to make
        if self.__game_over == False and len(self.orders) == 0 and self.__level_orders == 0:
            self.__end_service = True

    def _new_level_orders(self) -> None:
        """Cleans the board and starts the new orders"""
        self.orders.clear()
        total_orders = 3 + self.__level
        self.__level_orders = total_orders
        self.__spawn_delay = self.__total_frames // total_orders
        self.__order_spawn_timer = 3 *self.__fps


    def _start_level(self) -> None:
        """Starts the next level without changing the points and failures"""
        self.__level += 1
        self.__frames = self.__total_frames
        self.__end_service = False

        self.__pj1 = Chef(88, 48, 1, "down", tuple(self.__chef1_sprite["down"]))
        self.__pj2 = Chef(88, 112, 2, "down", tuple(self.__chef2_sprite["down"]))

        for row in self.__stations:
            for station in row:
                station.dish = None
                station.appliance_dish = None

        self._new_level_orders()

    def draw(self) -> None:
        """Renders the layout, game over and end of a level screens, kitchen stations, both chefs, and carried plates/ingredients."""
        pyxel.cls(0)

        #General clock
        pyxel.blt(176, 0, 0, 0, 96, 16, 16, colkey= 11)
        total_seconds = self.__frames // self.__fps
        seconds = total_seconds % 60
        minutes = total_seconds // 60
        pyxel.text(155, 6, f"{minutes:02d}:{seconds:02d}", 7)

        #Draw active orders
        for i in range(len(self.orders)):
            self.orders[i].draw(2 + i * 34, 2)

        #Draw failure crosses
        for i in range (self.MAX_FAILURES):
            pyxel.blt(144+ i *16, 16, * self.__failure_off, colkey= 11)
        for i in range (self.__failure_counter):
            pyxel.blt(144+ i *16, 16, * self.__failure_on, colkey= 11)

        #Draw score points and add the combo
        pyxel.text(108, 6, "PTS", 10)
        pyxel.text(108, 16, f"{self.__score}", 7)
        if self.__combo > 1:
            combo_points = (self.__combo - 1) *2
            pyxel.text(108, 24, f"+{combo_points}", 11)

        #Levels
        pyxel.text(126, 6, "LVL", 11)
        pyxel.text(126, 16, f"{self.__level}", 7)

        # Draw all kitchen tiles and any plates placed on them
        for row in self.__stations:
            for station in row:
                station.draw()

        # Draw both chefs and their carried items
        self._draw_chef_with_item(self.__pj1, self.__pj1_feedback)
        self._draw_chef_with_item(self.__pj2, self.__pj2_feedback)

        # Draw the end of level screen
        if self.__end_service == True:
            pyxel.rect(16, 32, 160, 112, 0)
            pyxel.rectb(16, 32, 160, 112, 7)
            title = f"LEVEL {self.__level} COMPLETE"
            score_text = f"SCORE: {self.__score}"
            prompt = "PRESS SPACE FOR NEXT LEVEL"
            pyxel.text((self.width - len(title) * 4) // 2, 54, title, 11)
            pyxel.text((self.width - len(score_text) * 4) // 2, 78, score_text, 10)
            pyxel.text((self.width - len(prompt) * 4) // 2, 106, prompt, 7)

        # Draw the game over screen
        if self.__game_over == True:
            pyxel.rect(16, 32, 160, 112, 0)
            pyxel.rectb(16, 32, 160, 112, 7)
            title = "GAME OVER"
            level_text = f"MAX LEVEL: {self.__level}"
            score_text = f"FINAL SCORE: {self.__score}"
            prompt = "PRESS Q TO QUIT"
            pyxel.text((self.width - len(title) * 4) // 2, 50, title, 8)
            pyxel.text((self.width - len(level_text) * 4) // 2, 70, level_text, 11)
            pyxel.text((self.width - len(score_text) * 4) // 2, 86, score_text, 10)
            pyxel.text((self.width - len(prompt) * 4) // 2, 112, prompt, 7)

    def _draw_chef_with_item(self, chef: Chef, feedback_timer: int) -> None:
        """Draws a chef sprite, their carried dish/ingredients, and action indicator."""
        pyxel.blt(chef.x, chef.y, *chef.image, colkey=11)
        if feedback_timer > 0:
            pyxel.text(chef.x - 2, chef.y - 4, "!", 0) # Action indicator

        if chef.dish is not None:
            if chef.dish.name == "":
                # Draw empty plate base and stack raw or chopped ingredients on top
                pyxel.blt(chef.x, chef.y - 6, *tuple(self.__dishes[""]), colkey=11)
                for idx in range(len(chef.dish.ingredients)):
                    pyxel.blt(chef.x, chef.y - 8 - (idx * 2), *chef.dish.ingredients[idx].image, colkey=11, scale = 0.65)
            else:
                # Draw the finished or ruined plated dish sprite directly
                pyxel.blt(chef.x, chef.y - 6, *chef.dish.image, colkey=11)

    def target_station(self, chef: Chef) -> Station | None:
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

        # Stablish the coordinates of the station
        col = target_x // 16
        row = (target_y - 32) // 16
        if 0 <= row < len(self.__stations) and 0 <= col < len(self.__stations[0]):
            return self.__stations[row][col]
        return None

