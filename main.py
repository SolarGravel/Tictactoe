import pygame
from tictactoe import TicTacToe
from pygame import Surface, font

SCREEN_SIZE = 500
CROSS_MARGIN = 80
CROSS_PADDING = 20
BG_COLOR = (255, 255, 255)
LINE_COLOR = (100, 100, 100)
TEXT_COLOR = (0, 0, 0)
X_COLOR = (255, 255, 0)
O_COLOR = (0, 255, 255)
SHAPE_WIDTH = 10

fonts: dict[float, font.Font] = {}


def main() -> None:
    running: bool = True
    is_playing: bool = True
    game: TicTacToe = TicTacToe()
    current_text: str = "Let's Play Tictactoe"

    pygame.init()
    pygame.font.init()

    screen: Surface = pygame.display.set_mode((SCREEN_SIZE, SCREEN_SIZE))

    while running:
        screen.fill(BG_COLOR)
        
        is_break, is_playing, new_text = event_loop(game, is_playing)
        
        if is_break:
            break
        
        if new_text != "":
            current_text = new_text

        draw_board(screen)
        draw_pieces(screen, board=game.board)
        
        text_position: tuple[float, float] = (
            SCREEN_SIZE / 2 - (len(current_text) * 7),
            CROSS_MARGIN / 2 - 30
        )
        
        draw_text(current_text, screen, 30, text_position)

        pygame.display.flip()

    pygame.quit()


def event_loop(game: TicTacToe, is_playing: bool) -> tuple[bool, bool, str]:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            return True, False, ""
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if not is_playing:
                break
            
            print(is_playing)
            
            square_idx: int = get_square(event.pos)
            print(f"Square: {square_idx}")

            if game.is_played(square_idx):
                return False, True, ""
            
            game.play_turn(square_idx)

            winning_state: str = game.check_win()
            
            print(f"Current win: {winning_state}")
            
            if winning_state == "":
                return False, True, f"{game.current_turn}'s Turn"
            elif winning_state == "O":
                return False, False, "O Won!"
                        
    return False, is_playing, ""


def draw_board(screen: Surface) -> None:
    pygame.draw.line(
        surface=screen,
        color=LINE_COLOR,
        start_pos=(
            (SCREEN_SIZE + CROSS_MARGIN) / 3,
            CROSS_MARGIN,
        ),
        end_pos=(
            (SCREEN_SIZE + CROSS_MARGIN) / 3,
            SCREEN_SIZE - CROSS_MARGIN,
        ),
    )

    pygame.draw.line(
        surface=screen,
        color=LINE_COLOR,
        start_pos=(
            (SCREEN_SIZE * 2 - CROSS_MARGIN) / 3,
            CROSS_MARGIN,
        ),
        end_pos=(
            (SCREEN_SIZE * 2 - CROSS_MARGIN) / 3,
            SCREEN_SIZE - CROSS_MARGIN,
        ),
    )

    pygame.draw.line(
        surface=screen,
        color=LINE_COLOR,
        start_pos=(
            CROSS_MARGIN,
            (SCREEN_SIZE + CROSS_MARGIN) / 3,
        ),
        end_pos=(
            SCREEN_SIZE - CROSS_MARGIN,
            (SCREEN_SIZE + CROSS_MARGIN) / 3,
        ),
    )

    pygame.draw.line(
        surface=screen,
        color=LINE_COLOR,
        start_pos=(
            CROSS_MARGIN,
            (SCREEN_SIZE * 2 - CROSS_MARGIN) / 3,
        ),
        end_pos=(
            SCREEN_SIZE - CROSS_MARGIN,
            (SCREEN_SIZE * 2 - CROSS_MARGIN) / 3,
        ),
    )


def draw_pieces(screen: Surface, board: list[str]) -> None:
    for square, piece in enumerate(board, start=0):
        if piece == "":
            continue

        match piece:
            case "O":
                position: list[float] = [0, 0]
                
                if square in [0, 3, 6]:
                    position[0] = (SCREEN_SIZE + CROSS_MARGIN * 4) / 6
                elif square in [1, 4, 7]:
                    position[0] = SCREEN_SIZE / 2
                elif square in [2, 5, 8]:
                    position[0] = (SCREEN_SIZE * 5 - CROSS_MARGIN * 4) / 6
                
                if square in [0, 1, 2]:
                    position[1] = (SCREEN_SIZE + CROSS_MARGIN * 4) / 6
                elif square in [3, 4, 5]:
                    position[1] = SCREEN_SIZE / 2
                elif square in [6, 7, 8]:
                    position[1] = (SCREEN_SIZE * 5 - CROSS_MARGIN * 4) / 6
                    
                pygame.draw.circle(
                    surface=screen,
                    color=O_COLOR,
                    center=position,
                    radius=(
                        (min(SCREEN_SIZE, SCREEN_SIZE) - CROSS_MARGIN * 2) / 3
                        - CROSS_PADDING
                    )
                    / 2,
                    width=SHAPE_WIDTH,
                )
            case "X":
                start_pos: list[float] = [0, 0]
                end_pos: list[float] = [0, 0]
                
                if square in [0, 3, 6]:
                    start_pos[0] = CROSS_MARGIN + CROSS_PADDING
                    end_pos[0] = (SCREEN_SIZE + CROSS_MARGIN) / 3 - CROSS_PADDING
                elif square in [1, 4, 7]:
                    start_pos[0] = (SCREEN_SIZE + CROSS_MARGIN) / 3 + CROSS_PADDING
                    end_pos[0] = (SCREEN_SIZE*2 - CROSS_MARGIN) / 3 - CROSS_PADDING
                elif square in [2, 5, 8]:
                    start_pos[0] = (SCREEN_SIZE*2 - CROSS_MARGIN) / 3 + CROSS_PADDING
                    end_pos[0] = SCREEN_SIZE - CROSS_MARGIN - CROSS_PADDING
                
                if square in [0, 1, 2]:
                    start_pos[1] = CROSS_MARGIN + CROSS_PADDING
                    end_pos[1] = (SCREEN_SIZE + CROSS_MARGIN) / 3 - CROSS_PADDING
                elif square in [3, 4, 5]:
                    start_pos[1] = (SCREEN_SIZE + CROSS_MARGIN) / 3 + CROSS_PADDING
                    end_pos[1] = (SCREEN_SIZE*2 - CROSS_MARGIN) / 3 - CROSS_PADDING
                elif square in [6, 7, 8]:
                    start_pos[1] = (SCREEN_SIZE*2 - CROSS_MARGIN) / 3 + CROSS_PADDING
                    end_pos[1] = SCREEN_SIZE - CROSS_MARGIN - CROSS_PADDING
                
                pygame.draw.line(
                    surface=screen,
                    color=X_COLOR,
                    start_pos=start_pos,
                    end_pos=end_pos,
                    width=SHAPE_WIDTH,
                )
                
                start_pos[0], end_pos[0] = end_pos[0], start_pos[0]
                
                pygame.draw.line(
                    surface=screen,
                    color=X_COLOR,
                    start_pos=start_pos,
                    end_pos=end_pos,
                    width=SHAPE_WIDTH,
                )


def get_square(position: tuple[float, float]) -> int:
    if (
        position[0] < CROSS_MARGIN
        or position[0] > SCREEN_SIZE - CROSS_MARGIN
        or position[1] < CROSS_MARGIN
        or position[1] > SCREEN_SIZE - CROSS_MARGIN
    ):
        return -1

    print(f"Clicked at {position}")

    if position[1] < (SCREEN_SIZE + CROSS_MARGIN) / 3:
        if position[0] < (SCREEN_SIZE + CROSS_MARGIN) / 3:
            return 0
        elif position[0] < (SCREEN_SIZE * 2 - CROSS_MARGIN) / 3:
            return 1
        elif position[0] < SCREEN_SIZE - CROSS_MARGIN:
            return 2
    elif position[1] < (SCREEN_SIZE * 2 - CROSS_MARGIN) / 3:
        if position[0] < (SCREEN_SIZE + CROSS_MARGIN) / 3:
            return 3
        elif position[0] < (SCREEN_SIZE * 2 - CROSS_MARGIN) / 3:
            return 4
        elif position[0] < SCREEN_SIZE - CROSS_MARGIN:
            return 5
    elif position[1] < SCREEN_SIZE - CROSS_MARGIN:
        if position[0] < (SCREEN_SIZE + CROSS_MARGIN) / 3:
            return 6
        elif position[0] < (SCREEN_SIZE * 2 - CROSS_MARGIN) / 3:
            return 7
        elif position[0] < SCREEN_SIZE - CROSS_MARGIN:
            return 8

    return -1


def draw_text(text: str, screen: Surface, font_size: int, position: tuple[float, float]) -> None:
    if font_size in fonts:
        label_font = fonts[font_size]
    else:
        label_font: font.Font = font.SysFont('Comic Sans MS', font_size)
        fonts[font_size] = label_font
    
    label: Surface = label_font.render(text, 1, TEXT_COLOR)
    screen.blit(label, position)


if __name__ == "__main__":
    main()
