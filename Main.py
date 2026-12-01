"""
Authors: Alejandro Ruiz Vázquez & Jorge Serrano Madrid. UC3M
Since: 2026-11-03
Version: 1.0

This is the main file of the project. It will create a Board object, that in
the init will initialize the game and will run the game.
"""


from board import Board
# Creating the board object will also initialize pyxel and make the game run,
# so no more code is needed in this file

board = Board(192, 176)
#main
