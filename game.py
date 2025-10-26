import random
import time
import copy

class TeekoPlayer:
    """ An object representation for an AI game player for the game Teeko.
    """
    board = [[' ' for j in range(5)] for i in range(5)]
    pieces = ['b', 'r']

    def __init__(self):
        """ Initializes a TeekoPlayer object by randomly selecting red or black as its
        piece color.
        """
        self.my_piece = random.choice(self.pieces)
        self.opp = self.pieces[0] if self.my_piece == self.pieces[1] else self.pieces[1]
        self.start_time = None
        self.time_limit = 4.9  # seconds

    def run_challenge_test(self):
        
        return True

    def make_move(self, state):
        """ Selects a (row, col) space for the next move. You may assume that whenever
        this function is called, it is this player's turn to move.

        Args:
            state (list of lists): should be the current state of the game as saved in
                this TeekoPlayer object. Note that this is NOT assumed to be a copy of
                the game state and should NOT be modified within this method (use
                place_piece() instead). Any modifications (e.g. to generate successors)
                should be done on a deep copy of the state.

                In the "drop phase", the state will contain less than 8 elements which
                are not ' ' (a single space character).

        Return:
            move (list): a list of move tuples such that its format is
                    [(row, col), (source_row, source_col)]
                where the (row, col) tuple is the location to place a piece and the
                optional (source_row, source_col) tuple contains the location of the
                piece the AI plans to relocate (for moves after the drop phase). In
                the drop phase, this list should contain ONLY THE FIRST tuple.

        Note that without drop phase behavior, the AI will just keep placing new markers
            and will eventually take over the board. This is not a valid strategy and
            will earn you no points.
        """
        
        p_count = sum(cell != ' ' for row in state for cell in row)
        drop_phase = p_count < 8

        
        self.start_time = time.time()
        bMove = None #best move
        bVal = float('-inf') #best value
        treeDepth = 3  #depth of tree


        #find best move
        for move, nState in self._succ(state, self.my_piece, drop_phase):
            value = self._min_value(nState, treeDepth - 1, drop_phase) #min value of successor
            if value > bVal:
                bVal = value
                bMove = move
            

            if time.time() - self.start_time > self.time_limit:  #check if time limit is reached
                break

        #if no move is found, make a random move
        if bMove is None:
            bMove = []

            (r, c) = (random.randint(0,4), random.randint(0,4))

            while state[r][c] != ' ':
                (r, c) = (random.randint(0,4), random.randint(0,4))
            bMove.insert(0, (r, c))


        return bMove

    def opponent_move(self, move):
        """ Validates the opponent's next move against the internal board representation.
        You don't need to touch this code.

        Args:
            move (list): a list of move tuples such that its format is
                    [(row, col), (source_row, source_col)]
                where the (row, col) tuple is the location to place a piece and the
                optional (source_row, source_col) tuple contains the location of the
                piece the AI plans to relocate (for moves after the drop phase). In
                the drop phase, this list should contain ONLY THE FIRST tuple.
        """
        #check if move is valid
        if len(move) > 1:
            sr, sc = move[1]

            if sr is not None and self.board[sr][sc] != self.opp:
                raise Exception("There is no piece at the source position")
            
            if abs(sr - move[0][0]) > 1 or abs(sc - move[0][1]) > 1:
                raise Exception('Invalid move: You can only move to adjacent squares')
            
        if self.board[move[0][0]][move[0][1]] != ' ':
            raise Exception("That position is already occupied")
        
        self.place_piece(move, self.opp)

    def place_piece(self, move, piece):
        """ Modifies the board representation using the specified move and piece

        Args:
            move (list): a list of move tuples such that its format is
                    [(row, col), (source_row, source_col)]
                where the (row, col) tuple is the location to place a piece and the
                optional (source_row, source_col) tuple contains the location of the
                piece the AI plans to relocate (for moves after the drop phase). In
                the drop phase, this list should contain ONLY THE FIRST tuple.

                This argument is assumed to have been validated before this method
                is called.
            piece (str): the piece ('b' or 'r') to place on the board
        """
        if len(move) > 1:
            self.board[move[1][0]][move[1][1]] = ' ' #remove piece 

        self.board[move[0][0]][move[0][1]] = piece  #place piece

    def print_board(self):
        """ Formatted printing for the board """
        for i, row in enumerate(self.board):
            line = f"{i}: " + ' '.join(row)
            print(line)

        print("   A B C D E")

    def game_value(self, state):
        """ Checks the current board status for a win condition

        Args:
        state (list of lists): either the current state of the game as saved in
            this TeekoPlayer object, or a generated successor state.

        Returns:
            int: 1 if this TeekoPlayer wins, -1 if the opponent wins, 0 if no winner
        """
        for row in state:   #check rows
            for i in range(2):  #check 2x2 boxes
                if row[i] != ' ' and row[i] == row[i+1] == row[i+2] == row[i+3]:  #check if 4 in a row
                    return 1 if row[i] == self.my_piece else -1   #return 1 if my piece, -1 if opp piece
        

        for cols in range(5):   #check cols
            for i in range(2):   #check 2x2 boxes
                if state[i][cols] != ' ' and state[i][cols] == state[i+1][cols] == state[i+2][cols] == state[i+3][cols]:
                    return 1 if state[i][cols] == self.my_piece else -1  #return 1 if my piece, -1 if opp piece
        

        for i in range(2):  #check \ diagonals
            for j in range(2):
                if state[i][j] != ' ' and state[i][j] == state[i+1][j+1] == state[i+2][j+2] == state[i+3][j+3]:   #check if 4 in a row
                    return 1 if state[i][j] == self.my_piece else -1   #return 1 if my piece, -1 if opp piece
                
        for i in range(3,5):  #check / diagonals
            for j in range(2):   #check 2x2 boxes
                if state[i][j] != ' ' and state[i][j] == state[i-1][j+1] == state[i-2][j+2] == state[i-3][j+3]:
                    return 1 if state[i][j] == self.my_piece else -1
                

        # 2x2 box wins
        for i in range(4):
            for j in range(4):
                if state[i][j] != ' ' and state[i][j] == state[i][j+1] == state[i+1][j] == state[i+1][j+1]:
                    return 1 if state[i][j] == self.my_piece else -1
        return 0

    def heuristic_value(self, state):
        
        gameValue = self.game_value(state)  #check if game is over
        if gameValue != 0:
            return gameValue
        
        score = 0 #initialize score
        
        grouup = [] #list of groups
        
        for i in range(5):
            for j in range(2):
                grouup.append([state[i][j+k] for k in range(4)])
                grouup.append([state[j+k][i] for k in range(4)])


        
        for i in range(2):
            for j in range(2):
                grouup.append([state[i+k][j+k] for k in range(4)])
        

        for i in range(3,5):
            for j in range(2):
                grouup.append([state[i-k][j+k] for k in range(4)])
        

        for i in range(4):
            for j in range(4):
                grouup.append([state[i+x][j+y] for x in (0,1) for y in (0,1)])
        

        
        for g in grouup:
            myCount = g.count(self.my_piece)
            oppCount = g.count(self.opp)
            if myCount > 0 and oppCount > 0:
                continue
            score += myCount - oppCount

        #
        return max(-1, min(1, score / 10.0))

    def _succ(self, state, piece, drop_phase):
        """Generate list of (move,new_state) pairs for piece."""
        succs = []
        if drop_phase:
            for r in range(5):
                for c in range(5):
                    if state[r][c] == ' ':
                        move = [(r, c)]
                        new_s = copy.deepcopy(state)
                        new_s[r][c] = piece
                        succs.append((move, new_s))
        else:
            for r in range(5):
                for c in range(5):
                    if state[r][c] == piece:
                        for dr in (-1, 0, 1):
                            for dc in (-1, 0, 1):
                                if dr == 0 and dc == 0:
                                    continue
                                nr, nc = r+dr, c+dc
                                if 0 <= nr < 5 and 0 <= nc < 5 and state[nr][nc] == ' ':
                                    move = [(nr, nc), (r, c)]
                                    new_s = copy.deepcopy(state)
                                    new_s[r][c] = ' '
                                    new_s[nr][nc] = piece
                                    succs.append((move, new_s))
        return succs

    def _max_value(self, state, depth, drop_phase):

        if time.time() - self.start_time > self.time_limit:
            return self.heuristic_value(state)
        
        gameValue = self.game_value(state)  #check if game is over
        if gameValue != 0 or depth == 0:  #if game is over or depth is 0, return heuristic value
            return self.heuristic_value(state)
        
        value = float('-inf')   #initialize value

        for _, ns in self._succ(state, self.my_piece, drop_phase):
            value = max(value, self._min_value(ns, depth-1, False))  #max of min values

        return value

    def _min_value(self, state, depth, drop_phase):

        #check if time limit is reached
        if time.time() - self.start_time > self.time_limit:
            return self.heuristic_value(state)
        
        gameValue = self.game_value(state)  #check if game is over

        if gameValue != 0 or depth == 0:  #if game is over or depth is 0, return heuristic value
            return self.heuristic_value(state)
        
        value = float('inf')  #initialize value

        for _, ns in self._succ(state, self.opp, drop_phase):
            value = min(value, self._max_value(ns, depth-1, False))  #min of max values

        return value

############################################################################
#
# THE FOLLOWING CODE IS FOR SAMPLE GAMEPLAY ONLY
#
############################################################################
def main():
    print('Hello, this is Samaritan')
    ai = TeekoPlayer()
    piece_count = 0
    turn = 0

    # drop phase
    while piece_count < 8 and ai.game_value(ai.board) == 0:

        # get the player or AI's move
        if ai.my_piece == ai.pieces[turn]:
            ai.print_board()
            move = ai.make_move(ai.board)
            ai.place_piece(move, ai.my_piece)
            print(ai.my_piece+" moved at "+chr(move[0][1]+ord("A"))+str(move[0][0]))
        else:
            move_made = False
            ai.print_board()
            print(ai.opp+"'s turn")
            while not move_made:
                try:
                    player_move = input("Move (e.g. B3) or 'q' to quit: ").strip().upper()
                    if player_move.lower() == 'q':
                        print("Game ended by player.")
                        return
                    
                    if len(player_move) != 2:
                        print("Invalid input format. Please use format like 'B3'")
                        continue
                        
                    if player_move[0] not in "ABCDE":
                        print("Column must be A, B, C, D, or E")
                        continue
                        
                    if not player_move[1].isdigit() or player_move[1] not in "01234":
                        print("Row must be 0, 1, 2, 3, or 4")
                        continue
                        
                    move = [(int(player_move[1]), ord(player_move[0])-ord("A"))]
                    ai.opponent_move(move)
                    move_made = True
                except ValueError as e:
                    print("Invalid input format. Please use format like 'B3'")
                except Exception as e:
                    print(f"Invalid move: {str(e)}")

        # update the game variables
        piece_count += 1
        turn += 1
        turn %= 2

    # move phase - can't have a winner until all 8 pieces are on the board
    while ai.game_value(ai.board) == 0:

        # get the player or AI's move
        if ai.my_piece == ai.pieces[turn]:
            ai.print_board()
            move = ai.make_move(ai.board)
            ai.place_piece(move, ai.my_piece)
            print(ai.my_piece+" moved from "+chr(move[1][1]+ord("A"))+str(move[1][0]))
            print("  to "+chr(move[0][1]+ord("A"))+str(move[0][0]))
        else:
            move_made = False
            ai.print_board()
            print(ai.opp+"'s turn")
            while not move_made:
                try:
                    move_from = input("Move from (e.g. B3) or 'q' to quit: ").strip().upper()
                    if move_from.lower() == 'q':
                        print("Game ended by player.")
                        return
                        
                    if len(move_from) != 2:
                        print("Invalid input format for source position. Please use format like 'B3'")
                        continue
                        
                    if move_from[0] not in "ABCDE":
                        print("Source column must be A, B, C, D, or E")
                        continue
                        
                    if not move_from[1].isdigit() or move_from[1] not in "01234":
                        print("Source row must be 0, 1, 2, 3, or 4")
                        continue
                        
                    move_to = input("Move to (e.g. B3): ").strip().upper()
                    if move_to.lower() == 'q':
                        print("Game ended by player.")
                        return
                        
                    if len(move_to) != 2:
                        print("Invalid input format for target position. Please use format like 'B3'")
                        continue
                        
                    if move_to[0] not in "ABCDE":
                        print("Target column must be A, B, C, D, or E")
                        continue
                        
                    if not move_to[1].isdigit() or move_to[1] not in "01234":
                        print("Target row must be 0, 1, 2, 3, or 4")
                        continue
                        
                    move = [(int(move_to[1]), ord(move_to[0])-ord("A")),
                           (int(move_from[1]), ord(move_from[0])-ord("A"))]
                    ai.opponent_move(move)
                    move_made = True
                except ValueError as e:
                    print("Invalid input format. Please use format like 'B3'")
                except Exception as e:
                    print(f"Invalid move: {str(e)}")

        # update the game variables
        turn += 1
        turn %= 2

    ai.print_board()
    if ai.game_value(ai.board) == 1:
        print("AI wins! Game over.")
    else:
        print("You win! Game over.")


if __name__ == "__main__":
    main()
