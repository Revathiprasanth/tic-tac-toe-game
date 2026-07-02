from tkinter import *
window=Tk()
window.geometry('600x600')
window.title('Cool Tic Tac Toe')
window.config(bg='#4A4466')

title=Label(window,text="Tic Tac Toe", font=("Ink Free", 27,"bold"), fg='#EAE0CF',bg='#4A4466')
title.grid(row=0, column=0,columnspan=3,pady=10)

board_frame = Frame(window, bg='#4A4466')
board_frame.grid(row=3,column=0)
window.grid_columnconfigure(0, weight=1)
window.grid_rowconfigure(3, weight=1)


buttons=[]

player='X'

board = [
    ["", "", ""],
    ["", "", ""],
    ["", "", ""]
]
result = Label(window,text="Player's X turn",font=("Ink Free", 20,'bold'),bg='#4A4466',fg="#F1F7D4")
result.grid(row=2, column=0, columnspan=3, pady=5)

def click(button,row,col):
    global player
    curent_player=player
    board[row][col]=player

    if player == 'X':
        button.config(text=f'X', font=('Ink Free',15,'bold'),bg='#6EADBC',fg='#4B5694',state=DISABLED)
        player='O'
        result.config(text="Player O's turn")

    else:
        button.config(text=f'O',font=('Ink Free',15,'bold'),bg='#9FCBAD',fg='#7288AE',state=DISABLED)
        player='X'
        result.config(text="Player X's turn")
    
    if check_win():
        result.config(text=f'{curent_player} WINS !!!!')
        result.grid(row=2,column=0,columnspan=3,pady=20)
        for row in buttons:
            for btn in row:
                btn.config(state=DISABLED)
    elif check_tie():
        result.config(text="IT'S A TIE!")
        result.grid(row=2,column=0,columnspan=3,pady=20)
    
for i in range(3):

    row_button=[]
    for a in range(3):
        

        
        button=Button(board_frame,width=8,height=4,relief='groove',cursor='hand2',
                      bg='#EAE0CF',activebackground='#4A4466')
        button.config(command=lambda b=button , r=i , c=a: click(b,r,c))
        button.grid(row=i+1,column=a,padx=7,pady=7)

        
        row_button.append(button)
    buttons.append(row_button)
def check_win():

    for row in board:
        if row[0] == row[1] == row[2] != "":
            return True

    for col in range(3):
        if board[0][col] == board[1][col] == board[2][col] != "":
            return True

    if board[0][0] == board[1][1] == board[2][2] != "":
        return True

    if board[0][2] == board[1][1] == board[2][0] != "":
        return True
    return False

def check_tie():
    for row in board:
        if '' in row:
            return False
    return True
    


window.mainloop()

