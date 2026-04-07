import random
import os
import copy
import msvcrt

SIZE = 4 #board size 


def create_board():
    #make one row [0,0,0,0] and repeat 4 times
    return [[0] * SIZE for _ in range(SIZE)] 

def print_board(board, score, best_score):
    clear_screen() #keep only one board by clearing the screen each time
    print("Score: ", score, "       Best score: ", best_score)
    line = "+" + "+".join (["------"]*(SIZE)) + "+" #make +----+----+----+----+
    print(line)
    for row in board:
        print("|" + "|".join(f"{n:^6}" if n!=0 else " "*6 for n in row) + "|") #row construction
        print(line)


def clear_screen():
    os.system("cls" if os.name == "nt" else "clear") 



def transpose_board(board):
    return [list(row) for row in zip(*board)]

def boards_equal(b1,b2):
    return b1==b2

def find_best_score():
    try:
        with open("best_score.txt", "r") as f :
            return int(f.read().strip())
    except(FileNotFoundError, ValueError):
        return 0
    
def keep_best_score(best_score):
    with open("best_score.txt", "w") as f:
        f.write(str(best_score))


def add_random(board):
    empty = []
    for i in range (SIZE):
        for j in range (SIZE):
            if board[i][j] == 0: 
                empty.append((i,j))
    if not empty:
        return
    i,j = random.choice(empty)
    board[i][j] = 4 if random.random()<0.1 else 2

def compress_row(row):
    new_row=[]
    
    for n in row: #looping through each number of the row
        if n!=0:  
            new_row.append(n) #if it is a number that's not zero,add it to the new row
    while len(new_row)<SIZE: 
        new_row.append(0) #fill the rest of the row with zeros
    
    return new_row

def merge_row(row):
    score = 0

    for i in range (SIZE-1): 
       if row[i] == row[i+1] and row[i]!=0:
           row[i] *= 2
           score+=row[i] # merge 2 and 2 - score 4, merge 64 and 64, score 128
           row[i+1] = 0
    return row,score

def move_left(board):
    new_board = []
    total_score = 0
    
    for row in board:
       row = compress_row(row)
       row, score = merge_row(row)
       row = compress_row(row)
       total_score +=score
       new_board.append(row)

    return new_board, total_score

def move_right(board):
    new_board = []
    total_score = 0
    for row in board : 
        reversed_row = row[::-1]
        reversed_row = compress_row(reversed_row)
        reversed_row, score = merge_row(reversed_row)
        reversed_row = compress_row(reversed_row)
        total_score +=score
        new_board.append(reversed_row[::-1])
    return new_board, total_score

def move_up(board):
    transposed  = transpose_board(board)
    new_board,score = move_left(transposed)
    return transpose_board(new_board), score

def move_down(board):
    transposed  =transpose_board(board)
    new_board, score = move_right(transposed)
    return transpose_board(new_board), score


def can_move(board):
    for i in range(SIZE):
        for j in range(SIZE):
            if board[i][j] == 0:
                return True
            if i<SIZE-1 and board[i][j] == board[i+1][j]:
                return True
            if j<SIZE-1 and board[i][j] == board[i][j+1]:
                return True
    return False

def has_2048(board):
    for row in board:
        for value in row:
            if value == 2048:
                return True
    return False

    

def main():
    board = create_board()
    add_random(board)
    add_random(board)

    score = 0
    best_score = find_best_score()

    while True:
        print_board(board, score, best_score)

        if has_2048(board):
            print("Congrats! You won!")
            break


        if not can_move(board):
            print("Game over :()")
            break

        move = input("Use w/a/s/d keys to move, q to quit  ").lower()
        if move=='q':
            print("Thank you for playing :)")
            break

        old_board = copy.deepcopy(board)

        if move== 'w':
            board, gained_score = move_up(board)
        elif move == 'a':
            board, gained_score = move_left(board)
        elif move == 's':
            board, gained_score = move_down(board)
        elif move == 'd':
            board, gained_score = move_right(board)
        else: 
            continue

        if not boards_equal(old_board, board):
            score += gained_score
            if score>best_score:
                best_score=score
                keep_best_score(best_score)

            add_random(board)



    """test_compress = [
        [2, 2, 0, 0],
        [2, 2, 2, 0],
        [2, 2, 4, 4],
        [2, 2, 2, 2]
    ]

    for row in test_compress:
        print(row, "+", compress_row(merge_row(row)))"""
    
    """board = [
        [2, 2, 0, 0],
        [2, 2, 2, 0],
        [2, 2, 4, 4],
        [2, 2, 2, 2]
    ]
    print("Before: ")
    for row in board:
        print(row)
    board = move_left(board)

    print("After move left: ")
    for row in board:
        print(row)

    print("After move up: ")
    for row in move_up(board):
        print(row)

    print("After move down: ")
    for row in move_down(board):
        print(row)"""

    
    """row = [2,2,2,2] 
    print("start: ", row)

    row = compress_row(row)
    print("After compress: ", row)

    row = merge_row(row)
    print("After merge: ", row)

    row = compress_row(row)
    print("result: ", row)"""

if __name__ =="__main__":
    main()