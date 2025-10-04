def tic_tac_toc(liste):
    print("Tic Tac Toe")
    print("*****************")
    print(f"*  {liste[0][0] }  | {liste[0][1]} | {liste[0][2] }   *")
    print("*  ---|---|---  *")
    print(f"*  {liste[1][0] }  | {liste[1][1]} | {liste[1][2] }   *")
    print("*  ---|---|---  *")
    print(f"*  {liste[2][0] }  | {liste[2][1]} | {liste[2][2] }   *")
    print("*****************")


liste=[[" "," "," "],[" "," "," "],[" "," "," "]]

def turn(t):
    while True:
        try:
            row = int(input("entrer row: ")) - 1
            column = int(input("entrer column: ")) - 1
        except ValueError:
            print("Use only numbers 1, 2, and 3, try again.")
            continue  # on recommence la boucle sans toucher à row/column

        if row not in [0, 1, 2] or column not in [0, 1, 2]:
            print("Use only numbers 1, 2, and 3, try again.")
            continue

        if liste[row][column] == " ":
            liste[row][column] = t
            break
        else:
            print("Already used, try again.")

def X_win(board):
    for row in board:
        if row.count("X") == 3:
            return True

    for col in range(3):
        if board[0][col] == board[1][col] == board[2][col] == "X":
            return True

    if board[0][0] == board[1][1] == board[2][2] == "X":
        return True
    if board[0][2] == board[1][1] == board[2][0] == "X":
        return True

    return False

def O_win(board):
    for row in board:
        if row.count("O") == 3:
            return True

    for col in range(3):
        if board[0][col] == board[1][col] == board[2][col] == "O":
            return True

    if board[0][0] == board[1][1] == board[2][2] == "O":
        return True
    if board[0][2] == board[1][1] == board[2][0] == "O":
        return True

    return False

def is_draw():
    for row in liste:
        if " " in row:
            return False
    return True

def play():
    tic_tac_toc(liste)
    while not is_draw(): 
        print("Player X's turn")
        turn('X')
        tic_tac_toc(liste)
        if X_win(liste):
            print("Player X wins!")
            return
        if is_draw():
            break

        print("Player O's turn")
        turn('O')
        tic_tac_toc(liste)
        if O_win(liste):
            print("Player O wins!")
            return
        if is_draw():
            break

    print("It's a draw!")
    tic_tac_toc(liste)

play()
