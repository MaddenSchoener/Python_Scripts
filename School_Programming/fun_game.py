# By submitting this assignment, I agree to the following:
#   "Aggies do not lie, cheat, or steal, or tolerate those who do."
#   "I have not given or received any unauthorized aid on this assignment."
#
# Names: Nandika Singh
#        Madden Schoener
#        Emily Yi
#        Andrew Burruss
# Section: 527
# Assignment: 10.13 LAB: Sum squares
# Date: 11 07 2023

# By submitting this assignment, I agree to the following:
#   "Aggies do not lie, cheat, or steal, or tolerate those who do."
#   "I have not given or received any unauthorized aid on this assignment."
#
# Names: Nandika Singh
#        Madden Schoener
#        Emily Yi
#        Andrew Burruss
# Section: 527
# Assignment: 10.13 LAB: Sum squares
# Date: 11 07 2023

#
#
import turtle as turtle

board = [[0,0,0,0,0],[0,0,0,0,0],[0,0,0,0,0],[0,0,0,0,0],[0,0,0,0,0]]

red = 2
#defines the variable for player 1 on the board
black = 1
#defines the variable for player 2 on the board

instructions_input = input('Would you like a copy of the instructions[Y/N]?: ')
if instructions_input == 'Y':
    f = open("intstruction_file.txt", "w+")
    f.write("We use a custom variant where a square does not equal victory\nYou enter coordinates as xy, it is a 5x5 grid starting at 0 going to 4, x represents rows and y represents collums\nDo not go outside the bounds or the game will crash :(\nhttps://www.di.fc.ul.pt/~jpn/gv/teeko.htm#:~:text=The%20game%20starts%20in%20an,orthogonal%20or%20diagonal%20empty%20cell.")
    f.close()

    print('You have been provided with a file to the link to the instructions')
elif instructions_input == 'N':
    print('I really think they would help :(, but ok...')
else:
    print('Invalid input, no file given')


def printboard():
  ''' Prints the empty board as a grid '''
  for i in range(5):
        for l in board[i]:
            if l == 0:
                print(0, end = '')
            if l == 1:
                print('\033[31m0\033[0m', end = '')
            if l == 2:
                print('\033[34m0\033[0m', end = '')
        print('')
    #goes through every spot on the board and prints the appropriate values to display

def turns_p1():
  ''' Takes input of where the user wants to place their move. Updates the board to represent their turn '''
  player1_turn = input('Where would you like to go, enter in xy co-ordiante format: ')
  #takes the input of player one as a (row)(collum) statement, ie. 14 would be second row 5th collum
  
  p1_work = False 
  
  while p1_work == False:
    input_check = False 

    while input_check == False:

        try: 
            int(player1_turn)
        except:
            player1_turn = input('Invalid input try again, enter in xy co-ordiante format: ')
        else:
            input_check = True

    p1_work = False

    if board[int(player1_turn[0])][int(player1_turn[1])] == 0:
            board[int(player1_turn[0])][int(player1_turn[1])] = 2
            p1_work = True
    else:
        player1_turn = input('Invalid input try again, enter in xy co-ordiante format: ')

def turns_p2():

  player2_turn = input('Where would you like to go, enter in xy co-ordiante format: ')
  #takes the input of player two as a (row)(collum) statement, ie. 14 would be second row 5th collum

  p2_work = False

  

  p2_work = False
  
  while p2_work == False:

    input_check = False
  
    while input_check == False:

      try: 
        int(player2_turn)
      except:
        player2_turn = input('Invalid input try again, enter in xy co-ordiante format: ')
      else:
        input_check = True


    if board[int(player2_turn[0])][int(player2_turn[1])] == 0:
            board[int(player2_turn[0])][int(player2_turn[1])] = 1
            p2_work = True
    else:
        player2_turn = input('Invalid input try again, enter in xy co-ordiante format: ')

  printboard()



def move_pieces():
  '''
  This function moves the pieces on the board
  '''
  
  
  #takes the input of player one as a (row)(collum) statement, ie. 14 would be second row 5th collum

  p1_work = False 
  
  while p1_work == False:
    print('error part 1')
    player1_turn = input('What peice do you want to move?: ')


    if board[int(player1_turn[0])][int(player1_turn[1])] == 2:
    #checks if there is a piece at the spot
        player1_move = input('Where would you like to go, enter in xy co-ordiante format: ') 
    

    #takes the input of where you want to move the piece
        player_1_space = space_to_move(player1_move)
    #finds the space which the piece is allowed to move
        if board[int(player1_move[0])][int(player1_move[1])] == 0 and player1_move in player_1_space:
          #makes sure the spot is both empty, and within the range of the peice
            board[int(player1_move[0])][int(player1_move[1])] = 2
          #moves the piece
            board[int(player1_turn[0])][int(player1_turn[1])] = 0
          #turns the spot the piece was blank
            p1_work = True
        else:
            print('Invalid input try again') 
    else: 
        print('Invalid space, try again')

  printboard()

  p2_work = False 
  
  winner_check(board)

  while p2_work == False:
    print('error part 2')

    player2_turn = input('What peice do you want to move?: ')
   #takes the input of player two as a (row)(collum) statement, ie. 14 would be second row 5th collum
  
    if board[int(player2_turn[0])][int(player2_turn[1])] == 1:
    #checks if there is a piece at the spot
        player2_move = input('Where would you like to go, enter in xy co-ordiante format: ')
    #takes the input of where you want to move the piece
        player_2_space = space_to_move(player2_move)
    #finds the area of which the peice is allowed to move
        if board[int(player2_move[0])][int(player2_move[1])] == 0 and player2_move in player_2_space:
          #makes sure the spot is both empty, and within the range of the peice
            board[int(player2_move[0])][int(player2_move[1])] = 1
          #moves the piece
            board[int(player2_turn[0])][int(player2_turn[1])] = 0
          #turns the spot the piece was blank
        else:
            print('Invalid input, try again')
    else:
        print('Invalid space, try again')
  printboard()
  winner_check(board)


def space_to_move(stringer):
  '''
  Finds the space that peices are allowed to move on the board
  '''
  x = int(stringer[0])
  y = int(stringer[1])
  #takes the place of which the peice is
  list_to_move = [f'{x-1}{y-1}',f'{x-0}{y-1}',f'{x+1}{y-1}',f'{x-1}{y-0}',f'{x-0}{y-0}',f'{x+1}{y-0}',f'{x-1}{y+1}',f'{x-0}{y+1}',f'{x+1}{y+1}']
  #creates a 3x3 grid around the peice to look at
  return list_to_move


def winner_check(board):
  '''
  Checks if there is a winner
  '''
  
  win_check = ''
  diagnals = [f'{board[0][0]}{board[1][1]}{board[2][2]}{board[3][3]}{board[4][4]}',
          f'{board[4][0]}{board[3][1]}{board[2][2]}{board[3][1]}{board[4][0]}',
          f'{board[1][0]}{board[2][1]}{board[3][2]}{board[4][3]}',
          f'{board[0][1]}{board[1][2]}{board[2][3]}{board[3][4]}',
          f'{board[0][3]}{board[1][2]}{board[2][1]}{board[3][0]}',
          f'{board[1][4]}{board[2][3]}{board[3][2]}{board[4][1]}'
          ]
  #defines every diagonal position
  for i in range(5):
      for l in range(5):
          win_check += f'{board[i][l]}'
      if '1111' in win_check:
          turtle.write('Black_Wins')
          return True
      elif '2222' in win_check:
          turtle.write('Red_Wins')
          return True
      win_check = ''
    #iterates through every horizontal line, turning it into a string, and checking if either party has won

  
  for i in range(5):
      for l in range(5):
          win_check += f'{board[l][i]}'
      if '1111' in win_check:
          turtle.write('Black_Wins')
          return True
      elif '2222' in win_check:
          turtle.write('Red_Wins')
          return True
      win_check = ''
    #iterates through every vertical line, and checking if either party has won


  for i in range(len(diagnals)):
      win_check = diagnals[i]
      if '1111' in win_check:
          turtle.write('Black_Wins')
          return True
      elif '2222' in win_check:
          turtle.write('Red_Wins')
          return True
      win_check = ''
      #iterates through every diagonal line, and checking if either party has won
  
diagnals = [f'{board[0][0]}{board[1][1]}{board[2][2]}{board[3][3]}{board[4][4]}',
          f'{board[4][0]}{board[3][2]}{board[2][2]}{board[1][3]}{board[0][4]}',
          f'{board[1][0]}{board[2][1]}{board[3][2]}{board[4][3]}',
          f'{board[0][1]}{board[1][2]}{board[2][3]}{board[3][4]}',
          f'{board[0][3]}{board[1][2]}{board[2][1]}{board[3][0]}',
          f'{board[1][4]}{board[2][3]}{board[3][2]}{board[4][1]}'
          ]



winner = False

for i in range(4):
    turns_p1()
    printboard()
    if winner_check(board) == True:
      break
    turns_p2()
    if winner_check(board) == True:
      break
#goes for four turns until people start moving peices
if winner_check(board) != True:
#checks to see if there is a winner
  while winner == False:
      move_pieces()
      printboard()
      winner = winner_check(board)
    #moving peices until a winner is found

turtle.Screen().exitonclick()