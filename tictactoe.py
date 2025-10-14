class TicTacToe:
    current_turn: str = "X"
    winner: str = ""
    board: list[str] = ["" for _ in range(9)]
    running: bool = True

    def play_turn(self, square_idx: int) -> None:
        self.board[square_idx] = self.current_turn
        self.current_turn = "O" if self.current_turn == "X" else "X"

    def check_win(self) -> str:
        if (
            self.board[0] == self.board[1] == self.board[2]
            or self.board[0] == self.board[4] == self.board[8]
            or self.board[0] == self.board[3] == self.board[6]
        ):
            self.running = False
            return self.board[0]
        elif self.board[1] == self.board[4] == self.board[7]:
            self.running = False
            return self.board[1]
        elif (
            self.board[2] == self.board[4] == self.board[6]
            or self.board[2] == self.board[5] == self.board[8]
        ):
            self.running = False
            return self.board[2]
        elif self.board[3] == self.board[4] == self.board[5]:
            self.running = False
            return self.board[3]
        elif self.board[6] == self.board[7] == self.board[8]:
            self.running = False
            return self.board[6]

        if self.board.count("") == 0:
            self.running = False
            return "T"

        return ""

    def is_played(self, square_idx: int) -> bool:
        return self.board[square_idx] != ""
