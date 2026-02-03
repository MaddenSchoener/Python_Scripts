#
import numpy as np
import turtle as turtle

board = [[1,0,0,0,0],[1,0,0,0,0],[1,0,0,0,0],[1,0,0,0,0],[0,0,0,0,0]]



red = 2
#player 1
black = 1
#player 2

def printboard():
    for i in range(5):
        for l in board[i]:
            if l == 0:
                print(0, end = '')
            if l == 1:
                print('\033[31m0\033[0m', end = '')
            if l == 2:
                print('\033[34m0\033[0m', end = '')
        print('')

def turns():
    player1_turn = input('Where would you like to go, enter in xy co-ordiante format: ')

    if board[int(player1_turn[0])][int(player1_turn[1])] == 0:
        board[int(player1_turn[0])][int(player1_turn[1])] = 1

    player2_turn = input('Where would you like to go, enter in xy co-ordiante format: ')

    if board[int(player2_turn[0])][int(player2_turn[1])] == 0:
        board[int(player2_turn[0])][int(player2_turn[1])] = 2
    
    printboard()

def move_pieces():
    player1_turn = input('What peice do you want to move?: ')

    if board[int(player1_turn[0])][int(player1_turn[1])] == 1:
        player1_move = input('Where would you like to go, enter in xy co-ordiante format: ')
        player_1_space = space_to_move(player1_move)
        if board[int(player1_move[0])][int(player1_move[1])] == 0 and player1_move in player_1_space:
            board[int(player1_move[0])][int(player1_move[1])] = 1
            board[int(player1_turn[0])][int(player1_turn[1])] = 0

    player2_turn = input('What peice do you want to move?: ')
    
    if board[int(player2_turn[0])][int(player2_turn[1])] == 2:
        player2_move = input('Where would you like to go, enter in xy co-ordiante format: ')
        player_2_space = space_to_move(player2_move)
        if board[int(player2_move[0])][int(player2_move[1])] == 0 and player2_move in player_2_space:
            board[int(player2_move[0])][int(player2_move[1])] = 2
            board[int(player2_turn[0])][int(player2_turn[1])] = 0


def space_to_move(stringer):
    x = int(stringer[0])
    y = int(stringer[1])
    list_to_move = [f'{x-1}{y-1}',f'{x-0}{y-1}',f'{x+1}{y-1}',f'{x-1}{y-0}',f'{x-0}{y-0}',f'{x+1}{y-0}',f'{x-1}{y+1}',f'{x-0}{y+1}',f'{x+1}{y+1}']
    return list_to_move


def winner_check(board):
    win_check = ''
    diagnals = [f'{board[0][0]}{board[1][1]}{board[2][2]}{board[3][3]}{board[4][4]}',
            f'{board[4][0]}{board[3][1]}{board[2][2]}{board[3][1]}{board[4][0]}',
            f'{board[1][0]}{board[2][1]}{board[3][2]}{board[4][3]}',
            f'{board[0][1]}{board[1][2]}{board[2][3]}{board[3][4]}',
            f'{board[0][3]}{board[1][2]}{board[2][1]}{board[3][0]}',
            f'{board[1][4]}{board[2][3]}{board[3][2]}{board[4][1]}'
            ]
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


    for i in range(len(diagnals)):
        win_check = diagnals[i]
        if '1111' in win_check:
            turtle.write('Black_Wins')
            return True
        elif '2222' in win_check:
            turtle.write('Red_Wins')
            return True
        win_check = ''

diagnals = [f'{board[0][0]}{board[1][1]}{board[2][2]}{board[3][3]}{board[4][4]}',
            f'{board[4][0]}{board[3][2]}{board[2][2]}{board[1][3]}{board[0][4]}',
            f'{board[1][0]}{board[2][1]}{board[3][2]}{board[4][3]}',
            f'{board[0][1]}{board[1][2]}{board[2][3]}{board[3][4]}',
            f'{board[0][3]}{board[1][2]}{board[2][1]}{board[3][0]}',
            f'{board[1][4]}{board[2][3]}{board[3][2]}{board[4][1]}'
            ]


printboard()
winner_check(board)

turtle.Screen().exitonclick()

'''
for i in range(4):
    turns()
winner = winner_check()
while winner == False:
    move_pieces()
    printboard()
    winner = winner_check()
'''
