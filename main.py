import pygame
from tictactoe import TicTacToe
from pygame import Surface

SCREEN_WIDTH = 500
SCREEN_HEIGHT = 500
CROSS_MARGIN = 80
CROSS_PADDING = 10
BG_COLOR = (255, 255, 255)
LINE_COLOR = (100, 100, 100)
X_COLOR = (255, 255, 0)
O_COLOR = (0, 255, 255)
SHAPE_WIDTH = 10


def main() -> None:
    running = True
    game: TicTacToe = TicTacToe()

    pygame.init()

    screen: Surface = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    screen.fill(BG_COLOR)

    while running:
        running = game_loop(screen, game)

    pygame.quit()


def game_loop(screen: Surface, game: TicTacToe) -> bool:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            return False
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            square_idx: int = get_square(event.pos)
            print(f"Square: {square_idx}")

            game.play_turn(square_idx)

            winning_state: str = game.check_win()

            if winning_state != "":
                pass #TODO Winning states

    draw_board(screen)
    draw_pieces(screen, board=game.board)

    pygame.display.flip()

    return True


def draw_board(screen: Surface) -> None:
    pygame.draw.line(
        surface=screen,
        color=LINE_COLOR,
        start_pos=(
            (SCREEN_HEIGHT + CROSS_MARGIN) / 3,
            CROSS_MARGIN,
        ),
        end_pos=(
            (SCREEN_HEIGHT + CROSS_MARGIN) / 3,
            SCREEN_HEIGHT - CROSS_MARGIN,
        ),
    )

    pygame.draw.line(
        surface=screen,
        color=LINE_COLOR,
        start_pos=(
            (SCREEN_HEIGHT * 2 - CROSS_MARGIN) / 3,
            CROSS_MARGIN,
        ),
        end_pos=(
            (SCREEN_HEIGHT * 2 - CROSS_MARGIN) / 3,
            SCREEN_HEIGHT - CROSS_MARGIN,
        ),
    )

    pygame.draw.line(
        surface=screen,
        color=LINE_COLOR,
        start_pos=(
            CROSS_MARGIN,
            (SCREEN_WIDTH + CROSS_MARGIN) / 3,
        ),
        end_pos=(
            SCREEN_WIDTH - CROSS_MARGIN,
            (SCREEN_WIDTH + CROSS_MARGIN) / 3,
        ),
    )

    pygame.draw.line(
        surface=screen,
        color=LINE_COLOR,
        start_pos=(
            CROSS_MARGIN,
            (SCREEN_WIDTH * 2 - CROSS_MARGIN) / 3,
        ),
        end_pos=(
            SCREEN_WIDTH - CROSS_MARGIN,
            (SCREEN_WIDTH * 2 - CROSS_MARGIN) / 3,
        ),
    )


def draw_pieces(screen: Surface, board: list[str]) -> None:
    for square, piece in enumerate(board, start=0):
        if piece == "":
            continue

        position: list[float] | tuple = [0, 0]

        if square in [0, 1, 2]:
            position[1] = (SCREEN_WIDTH + CROSS_MARGIN * 4) / 6
        elif square in [3, 4, 5]:
            position[1] = SCREEN_WIDTH / 2
        elif square in [6, 7, 8]:
            position[1] = (SCREEN_WIDTH * 5 - CROSS_MARGIN * 4) / 6

        if square in [0, 3, 6]:
            position[0] = (SCREEN_HEIGHT + CROSS_MARGIN * 4) / 6
        elif square in [1, 4, 7]:
            position[0] = SCREEN_HEIGHT / 2
        elif square in [2, 5, 8]:
            position[0] = (SCREEN_HEIGHT * 5 - CROSS_MARGIN * 4) / 6

        match piece:
            case "O":
                pygame.draw.circle(
                    surface=screen,
                    color=O_COLOR,
                    center=position,
                    radius=(
                        (min(SCREEN_HEIGHT, SCREEN_WIDTH) - CROSS_MARGIN * 2) / 3
                        - CROSS_PADDING * 2
                    )
                    / 2,
                    width=SHAPE_WIDTH,
                )
            case "X":
                pygame.draw.circle(
                    surface=screen,
                    color=X_COLOR,
                    center=position,
                    radius=(
                        (min(SCREEN_HEIGHT, SCREEN_WIDTH) - CROSS_MARGIN * 2) / 3
                        - CROSS_PADDING * 2
                    )
                    / 2,
                    width=SHAPE_WIDTH,
                )


def get_square(position: tuple[float, float]) -> int:
    if (
        position[0] < CROSS_MARGIN
        or position[0] > SCREEN_WIDTH - CROSS_MARGIN
        or position[1] < CROSS_MARGIN
        or position[1] > SCREEN_WIDTH - CROSS_MARGIN
    ):
        return -1

    print(f"Clicked at {position}")

    if position[1] < (SCREEN_HEIGHT + CROSS_MARGIN) / 3:
        if position[0] < (SCREEN_WIDTH + CROSS_MARGIN) / 3:
            return 0
        elif position[0] < (SCREEN_WIDTH * 2 - CROSS_MARGIN) / 3:
            return 1
        elif position[0] < SCREEN_WIDTH - CROSS_MARGIN:
            return 2
    elif position[1] < (SCREEN_WIDTH * 2 - CROSS_MARGIN) / 3:
        if position[0] < (SCREEN_WIDTH + CROSS_MARGIN) / 3:
            return 3
        elif position[0] < (SCREEN_WIDTH * 2 - CROSS_MARGIN) / 3:
            return 4
        elif position[0] < SCREEN_WIDTH - CROSS_MARGIN:
            return 5
    elif position[1] < SCREEN_WIDTH - CROSS_MARGIN:
        if position[0] < (SCREEN_WIDTH + CROSS_MARGIN) / 3:
            return 6
        elif position[0] < (SCREEN_WIDTH * 2 - CROSS_MARGIN) / 3:
            return 7
        elif position[0] < SCREEN_WIDTH - CROSS_MARGIN:
            return 8

    return -1


if __name__ == "__main__":
    main()
