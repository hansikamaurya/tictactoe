def print_board(board) -> None:
       print(board[0]+ " | " +board[1]+ " | " +board[2])
       print("__________")
       print(board[3]+ " | " +board[4]+ " | " +board[5])
       print("__________")
       print(board[6]+ " | " +board[7]+ " | " +board[8])

def player_input() -> None:
       inp=int(input("enter number (1-9): "))
       if inp>=1 and inp<=9 and board[inp-1]=="-":
              board[inp-1]=player
       else:
              print("invalid")


def check_for_win(board) -> None:
       global winner
       #horizontal
       if board[0]==board[1]==board[2] and board[1]!="-":
              winner=board[1]
       elif board[3]==board[4]==board[5] and board[3]!="-":
              winner=board[3]
       elif board[6]==board[7]==board[8] and board[6]!="-":
              winner=board[6]
       #vertical
       elif board[0]==board[3]==board[6] and board[0]!="-":
              winner=board[0]
       elif board[1]==board[4]==board[7] and board[1]!="-":
              winner=board[1]
       elif board[2]==board[5]==board[8] and board[2]!="-":
              winner=board[2]
       #diagonal
       elif board[0]==board[4]==board[8] and board[0]!="-":
              winner=board[0]
       elif board[2]==board[4]==board[6] and board[2]!="-":
              winner=board[2]

def switch_player(player) -> None:
       if player=="X":
              return "O"
       else:
              return "X"

board =["-","-","-","-","-","-","-","-","-"]
player="X"
winner = None
while winner is None:
       print_board(board)
       player_input()
       check_for_win(board)
       if winner is None: 
              player=switch_player(player)
              
if "-" not in board and winner is None:
       print("IT'S A DRAW")
else: 
       print_board(board)
       print(f"\n WINNER IS {winner}\n")
