from minesweeper.gen import *
from time import time
import sys
import readchar
from datetime import timedelta
import json
from pathlib import Path

true = True
false = False
score = None


def main() -> None:
    global start_time
    start_time = time()
    cur_x = 0
    cur_y = 0

    size_x = int(input("Gride Size: "))
    size_y = size_x                 
    mines = round(size_x*size_y*.15)
    board = generate(size_x,size_y,mines)

    global spaces_left
    spaces_left = len(board)*len(board[0]) - mines

    print("\033[H\033[2J\033[3J", end="", flush=True)
    print(show(board,[cur_x,cur_y]))

    while True:
        a = readchar.readkey()
        if a == "w":
            cur_y = max(0,cur_y-1)
        if a == "s":
            cur_y = min(size_y-1, cur_y+1)
        if a == "a":
            cur_x = max(0,cur_x-1)
        if a == "d":
            cur_x = min(size_x-1, cur_x+1)
        if a == "e":
            board = reveal_field(board, cur_x, cur_y, false)
        if a == "q":
            board = reveal_field(board, cur_x, cur_y, true)
        print("\033[H\033[2J\033[3J", end="", flush=True)
        print("mines: "+ str(mines))
        print(show(board,[cur_x,cur_y]), end="")
        if spaces_left == 0: won()

    

def show(board, pos):
    frame = "┌"
    for i in range(0, len(board[0])):
        frame += "──"
    frame += "┐"
    for i in range(0, len(board)):
        frame += "\n\r│"
        for j in range(0,len(board[i])):
            if pos[0] == j and pos[1] == i:
                frame += "\033[43m"
            else:
                frame += "\033[0m"
            
            if board[j][i][1] == 1:
                if board[j][i][0] == 0:
                    frame += "  "
                else:
                    frame += " "+str(board[j][i][0])
            elif board[j][i][1] == 2:
                frame += "\033[31m<|\033[0m"
            else:
                frame += "[]"
        frame += "\033[0m│"

    frame += "\n\r└"
    for i in range(0, len(board[0])):
        frame += "──"
    frame += "┘"
    return frame

def control():
    return

def lost():
    print("\nda war eine Mine, du hast verloren")
    sys.exit(1)

def won():
    global start_time
    global score 
    score = timedelta(seconds=int(time() - start_time))
    print(f"\ndu hast gewonnen!\ndu hast {timedelta(seconds=int(time() - start_time))} gebraucht")
    sys.exit(1)

def reveal_field(board,x,y,action):
    global spaces_left

    if x < 0: return board
    if y < 0: return board
    if y >= len(board): return board
    if x >= len(board[y]): return board
    if board[x][y][1] == 1: return board
    if action:
        board[x][y][1] = 0 if board[x][y][1] == 2 else 2
        return board

    if board[x][y][1] == 2: return board
    if board[x][y][0] == 9: lost()

    
    #print(x,y)
    
    board[x][y][1] = 1
    if board[x][y][0] == 0:
        board = reveal_field(board,x+1,y+1,false)
        board = reveal_field(board,x  ,y+1,false)
        board = reveal_field(board,x-1,y+1,false)
        board = reveal_field(board,x+1,y  ,false)
        board = reveal_field(board,x-1,y  ,false)
        board = reveal_field(board,x+1,y-1,false)
        board = reveal_field(board,x  ,y-1,false)
        board = reveal_field(board,x-1,y-1,false)
    
    spaces_left -= 1
    return board
"""
daten = {
    "game_keys": "minesweeper",
    "Highscore": score,
    "Launch_code": "minesweeper",
        }

with open("config.json", "w", encoding="utf-8") as f:
    json.dump(daten, f, indent=4, ensure_ascii=False)
"""
if __name__ == "__main__":
    main()