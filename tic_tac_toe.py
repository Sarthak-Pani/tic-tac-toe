import random

def display_board(board):
    print('-------------')
    print('|' ,board[7], '|' ,board[8], '|' ,board[9], '|')
    print('-------------')
    print('|' ,board[4], '|' ,board[5], '|' ,board[6], '|')
    print('-------------')
    print('|' ,board[1], '|' ,board[2], '|' ,board[3], '|')
    print('-------------')
    
def player_input():
    marker=''
    #keep asking player 1 to choose X or O
    while marker!='X' and marker!='O':
        marker=input('Player 1, please choose X or O: ').upper()
    player1=marker
    #assign player 2, the opposite of what player 1 chooses
    if player1=='X':
        player2='O'
    else:
        player2='X'
    return (player1,player2) # output is returned as a tuple
    
def place_marker(board,marker,position):
    board[position]=marker
    
def win_check(board,mark):
    if (board[1]==mark and board[2]==mark and board[3]==mark):
        return True
    
    if (board[4]==mark and board[5]==mark and board[6]==mark):
        return True

    if (board[7]==mark and board[8]==mark and board[9]==mark):
        return True

    if (board[1]==mark and board[4]==mark and board[7]==mark):
        return True

    if (board[2]==mark and board[5]==mark and board[8]==mark):
        return True

    if (board[3]==mark and board[6]==mark and board[9]==mark):
        return True

    if (board[3]==mark and board[5]==mark and board[7]==mark):
        return True

    if (board[1]==mark and board[5]==mark and board[9]==mark):
        return True
    
    return False
    
def choose_first():
    toss=random.randint(0,1)
    if toss == 0:
        return 'Player 1'
    else:
        return 'Player 2'
        
def space_check(board, position):
    return board[position] == ' '        

def full_board_check(board):
    for pos in range(1,10):
        if space_check(board,pos):
            return False

        '''
        this if block here means that
        if spac_check returns True then
        we return False
        meaning
        that if there's a space then board is 
        not full and we return False 
        '''
    return True   # means board is full 

def player_choice(board):
    position=0  # placeholder with value 0 as index 0 means nothing's happening
    while position not in range(1,10) or not space_check(board,position):      # This keeps looping if the number is out of bounds or the space is taken.
        position=int(input('enter the position you want to enter value into (1-9): '))
    return position
    
def replay():
    choice=input('Play again ? Yes or No').upper()
    return choice=='YES'


print('Welcome to Tic Tac Toe!')

while True:
    # Setting the game up here
    the_board=[' ']*10
    player1_marker,player2_marker=player_input()

    turn=choose_first()
    print(turn,'will go first')

    play_game=input('ready to play ? y or n').lower()

    if play_game=='y':
        game_on=True
    else:
        game_on=False

    while game_on:

        #Player 1 Turn
        if turn=='Player 1':
            # showing board
            display_board(the_board)
            # choosing position
            position=player_choice(the_board)
            # placing marker on position
            place_marker(the_board,player1_marker,position)
            # checking if they won 
            if win_check(the_board,player1_marker):
                display_board(the_board)
                print('Player 1 WON')
                game_on=False
            else:
                if full_board_check(the_board):
                    display_board(the_board)
                    print('Its a TIE')
                    game_on=False  # we can write break instead
                else:
                    turn='Player 2'
        else:
            # showing board
            display_board(the_board)
            # choosing position
            position=player_choice(the_board)
            # placing marker on position
            place_marker(the_board,player2_marker,position)
            # checking if they won 
            if win_check(the_board,player2_marker):
                display_board(the_board)
                print('Player 2 WON')
                game_on=False
            else:
                if full_board_check(the_board):
                    display_board(the_board)
                    print('Its a TIE')
                    game_on=False  # we can write break instead
                else:
                    turn='Player 1'
            
        

    if not replay():
        break


