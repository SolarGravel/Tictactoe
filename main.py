def main() -> None:
    current_play: int | str
    current_turn: str = "X"
    winner: str = ""
    board: list[str] = [str(i) for i in range(1, 10)]

    print("Tik Tac Toe!")

    for _ in range(9):
        print(get_board(board))

        current_play = square_input(current_turn)
        print("\n")

        board[current_play - 1] = current_turn
        current_turn = "O" if current_turn == "X" else "X"

        winner = check_win(board)

        if winner != "":
            print(get_board(board))
            print(f"The winner is {winner}!")
            return

    print("Oh no! This is a tie.")


def square_input(current_turn: str) -> int:
    while True:
        current_play = input(f"({current_turn}) Choose a square to play: ")

        if not current_play.isdigit():
            print("Please type an number for the square.")

        current_play = int(current_play)

        if current_play <= 0 or current_play > 9:
            print("\nThis space doesn't exist, try again.")
        else:
            break

    return current_play


def check_win(board: list[str]) -> str:
    if (
        board[0] == board[1] == board[2]
        or board[0] == board[4] == board[8]
        or board[0] == board[3] == board[6]
    ):
        return board[0]
    elif board[1] == board[4] == board[7]:
        return board[1]
    elif board[2] == board[4] == board[6] or board[2] == board[5] == board[8]:
        return board[2]
    elif board[3] == board[4] == board[5]:
        return board[3]
    elif board[6] == board[7] == board[8]:
        return board[6]

    return ""


def get_board(board) -> str:
    return (
        f" {board[0]} | {board[1]} | {board[2]} \n"
        "-----------\n"
        f" {board[3]} | {board[4]} | {board[5]}  \n"
        "-----------\n"
        f" {board[6]} | {board[7]} | {board[8]} "
    )


if __name__ == "__main__":
    main()
