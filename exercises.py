class Game:
    def __init__(self):
        """Initialize the game state"""
        self.turn = 'X'  
        self.tie = False  
        self.winner = None  
        self.board = {
            'a1': None, 'b1': None, 'c1': None,
            'a2': None, 'b2': None, 'c2': None,
            'a3': None, 'b3': None, 'c3': None,
        }

    def print_board(self):
        """Visualize the current state of the game board"""
        b = self.board
        print(f"""
        A   B   C
    1)  {b['a1'] or ' '} | {b['b1'] or ' '} | {b['c1'] or ' '}
        ----------
    2)  {b['a2'] or ' '} | {b['b2'] or ' '} | {b['c2'] or ' '}
        ----------
    3)  {b['a3'] or ' '} | {b['b3'] or ' '} | {b['c3'] or ' '}
  """)

    def print_message(self):
        """Update users about the current status of the game"""
        if self.tie:
            print("Tie game!")
        elif self.winner:
            print(f"{self.winner} wins the game!")
        else:
            print(f"It's player {self.turn}'s turn!")

    def render(self):
        """Consolidate board and message rendering"""
        self.print_board()
        self.print_message()

    def get_move(self):
        """Handle player input and validate moves"""
        while True:
            move = input(f"Enter a valid move (example: A1): ").lower()
            
            if move not in self.board:
                print("Invalid move, please enter a valid position.")
                continue
            
            if self.board[move] is not None:
                print("That position is already taken, please choose an empty space.")
                continue
            
            self.board[move] = self.turn
            break

    def check_for_winner(self):
        """Check for winning conditions"""

        if (self.board['a1'] and 
            self.board['a1'] == self.board['b1'] == self.board['c1']):
            self.winner = self.board['a1']
            return True
        
        if (self.board['a2'] and 
            self.board['a2'] == self.board['b2'] == self.board['c2']):
            self.winner = self.board['a2']
            return True
        
        if (self.board['a3'] and 
            self.board['a3'] == self.board['b3'] == self.board['c3']):
            self.winner = self.board['a3']
            return True
        
        # Check columns
        if (self.board['a1'] and 
            self.board['a1'] == self.board['a2'] == self.board['a3']):
            self.winner = self.board['a1']
            return True
        
        if (self.board['b1'] and 
            self.board['b1'] == self.board['b2'] == self.board['b3']):
            self.winner = self.board['b1']
            return True
        
        if (self.board['c1'] and 
            self.board['c1'] == self.board['c2'] == self.board['c3']):
            self.winner = self.board['c1']
            return True
        
        # Check diagonals
        if (self.board['a1'] and 
            self.board['a1'] == self.board['b2'] == self.board['c3']):
            self.winner = self.board['a1']
            return True
        
        if (self.board['a3'] and 
            self.board['a3'] == self.board['b2'] == self.board['c1']):
            self.winner = self.board['a3']
            return True
        
        return False

    def check_for_tie(self):
        """Check if the game ended in a tie"""
        # Check if all spaces are filled and there's no winner
        if all(self.board[pos] is not None for pos in self.board) and not self.winner:
            self.tie = True
            return True
        return False

    def switch_turn(self):
        """Alternate between X and O players"""
        if self.turn == 'X':
            self.turn = 'O'
        else:
            self.turn = 'X'

    def play_game(self):
        """Main game loop"""
        print("Welcome to Tic-Tac-Toe!")
        print("Shall we play a game?")
        
        while not self.winner and not self.tie:
            self.render()
            self.get_move()
            self.check_for_winner()
            self.check_for_tie()
            
            if not self.winner and not self.tie:
                self.switch_turn()
        
        self.render()


# Create and run the game
if __name__ == "__main__":
    game_instance = Game()
    game_instance.play_game()
