import pygame
from constants import DEFAULT_STARTING_POSITION
from core.scene_manager import SceneManager
from games.chess.board import Board
from games.chess.pieces.side import Side
from scenes.menus.main_menu import MainMenu

def get_sides_pieces(board, is_player_white):
    engines_side_pieces = []
    players_side_pieces = []
    for i in range(8):
        for j in range(8):
            if (board[i][j][0] == "w" and is_player_white) or (board[i][j][0] == "b" and not is_player_white):
                players_side_pieces.append(board[i][j][1])

def app():

    is_player_white = False

    board = Board(is_player_white)
    engines_side = Side(board, not is_player_white, False)
    players_side = Side(board, is_player_white, True)

    starting_position = DEFAULT_STARTING_POSITION

    board.print()
    ## pygame.init()
    # scene_manager = SceneManager()
    # scene_manager.change_scene(MainMenu(scene_manager))  # First scene

    # while scene_manager.running:
    #     scene_manager.run_frame()

    # pygame.quit()