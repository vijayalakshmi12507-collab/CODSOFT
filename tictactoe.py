import random

board = [" " for _ in range(9)]

def show_board():
    print()
    print(board[0], "|", board[1], "|", board[2])
    print("--+---+--")
    print(board[3], "|", board[4], "|", board[5])
    print("--+---+--")
    print(board[6], "|", board[7], "|", board[8])
    print()

def check_winner(player):
    wins = [
        [0, 1, 2],
        [3, 4, 5],
        [6, 7, 8],
        [0, 3, 6],
        [1, 4, 7],
        [2, 5, 8],
        [0, 4, 8],
        [2, 4, 6]
    ]

    for combo in wins:
        if (board[combo[0]] == player and
            board[combo[1]] == player and
            board[combo[2]] == player):
            return True

    return False


while True:
    show_board()

    try:
        position = int(input("Enter position (1-9): "))
    except ValueError:
        print("Please enter a valid number!")
        continue

    if position < 1 or position > 9:
        print("Invalid position!")
        continue

    if board[position - 1] != " ":
        print("Position already taken!")
        continue

    board[position - 1] = "X"

    if check_winner("X"):
        show_board()
        print("Congratulations! You Win!")
        break

    if " " not in board:
        show_board()
        print("It's a Draw!")
        break

    available = []

    for i in range(9):
        if board[i] == " ":
            available.append(i)

    computer = random.choice(available)
    board[computer] = "O"

    print("Computer chose:", computer + 1)
    show_board()

    if check_winner("O"):
        print("Computer Wins!")
        break

    if " " not in board:
        print("It's a Draw!")
        break
