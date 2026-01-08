# Simple Tic-Tac-Toe using DFS (Minimax)

board = [' '] * 9

def show():
    print(board[0:3])
    print(board[3:6])
    print(board[6:9])
    print()

def win(p):
    return ((board[0]==board[1]==board[2]==p) or
            (board[3]==board[4]==board[5]==p) or
            (board[6]==board[7]==board[8]==p) or
            (board[0]==board[3]==board[6]==p) or
            (board[1]==board[4]==board[7]==p) or
            (board[2]==board[5]==board[8]==p) or
            (board[0]==board[4]==board[8]==p) or
            (board[2]==board[4]==board[6]==p))

def dfs(turn):
    if win('O'): return 1
    if win('X'): return -1
    if ' ' not in board: return 0

    scores = []
    for i in range(9):
        if board[i] == ' ':
            board[i] = turn
            score = dfs('X' if turn == 'O' else 'O')
            board[i] = ' '
            scores.append(score)

    return max(scores) if turn == 'O' else min(scores)

def ai_move():
    best, move = -2, 0
    for i in range(9):
        if board[i] == ' ':
            board[i] = 'O'
            score = dfs('X')
            board[i] = ' '
            if score > best:
                best, move = score, i
    return move

print("Positions: 0-8")
while True:
    show()
    user = int(input("Your move (0-8): "))
    board[user] = 'X'

    if win('X'):
        show()
        print("You win!")
        break

    if ' ' not in board:
        print("Draw!")
        break

    board[ai_move()] = 'O'

    if win('O'):
        show()
        print("AI wins!")
        break