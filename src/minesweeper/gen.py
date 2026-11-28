from random import randint

def random_px(board):
        x = randint(0,len(board)-1)
        y = randint(0,len(board[0])-1)
        if board[x][y][0] == 9:
            random_px(board)
            
        else:
            board[x][y][0] = 9
        return board

def check_mine(x,y,board):
    connected_mine = 0

    for i,j in ((1,1),(0,1),(-1,1),(1,0),(-1,0),(1,-1),(0,-1),(-1,-1)):
            if x+i < 0: continue
            if y+j < 0: continue
            if x+i >= len(board): continue
            if y+j >= len(board[y]): continue
            if board[x+i][y+j][0] == 9:
                connected_mine += 1
    return connected_mine

def init_board(x,y):
    board = []
    for i in range(y):
        row = []
        for j in range(x):
              row.append([0,0])
        board.append(row)
    return board
        

def generate(size_x, size_y,mines):

    board = init_board(size_x,size_y)
    for i in range(mines): #loop for mines
        random_px(board)

    for i in range(len(board)):
         for j in range(len(board[0])):
            if board[i][j][0] == 9:
                   continue
            else: 
                   board[i][j][0] = check_mine(i,j,board)
                   
    return board