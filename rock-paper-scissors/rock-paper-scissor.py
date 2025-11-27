import random
from tkinter import *

player_score = 0
computer_score = 0

def playerMove(player_move):
    op_move = computermove()
    compute_move(player_move,op_move)
    return

    
def computermove():
    num = random.random()
    if num < 1/3:
        return "rock"
    elif num < 2/3:
        return "paper"
    else:
        return "scissor"

def compute_move(player,computer):
    
    global player_score,computer_score
        
    if player == computer:
        result_label.config(text = "It's a Tie")
        moves_label.config(text = f"player chose: {player.title()} \n computer chose: {computer.title()}")
        
    elif(player == "rock" and computer == "scissor") or (player == "paper" and computer == "rock") or (player == "scissor" and computer == "paper"):
        result_label.config(text = "You Win!!")
        moves_label.config(text = f"player chose: {player.title()} \n computer chose: {computer.title()}")
        player_score += 1
    else:
        result_label.config(text = "computer Wins")
        moves_label.config(text = f"player chose: {player.title()} \n computer chose: {computer.title()}")
        computer_score +=1
        
    score_label.config(text = f"Player:{player_score}  Computer: {computer_score}")


def restart_game():
    global player_score,computer_score
    player_score = 0
    computer_score = 0
    score_label.config(text = f"Player:0 \t Computer: 0")
    moves_label.config(text = "")
    result_label.config(text = "")




BG = "#FCEDBB"         
    
window = Tk()

window.config(bg=BG)
window.geometry("700x700")
window.title("Rock • Paper • Scissors")


title_label = Label(window,text="Rock • Paper • Scissors",font=("Segoe UI", 24, "bold"),bg=BG,fg = "black")
title_label.pack(pady=(40,10))


info_label = Label(window,text="choose your move...",font=("Segoe UI", 20),bg=BG,fg = "grey")
info_label.pack(pady=(15,10))


button_frame = Frame(window, bg=BG)
button_frame.pack(pady=(50, 0), anchor="center")
rock_img = PhotoImage(file="rock-paper-scissors/fist.png").subsample(7, 7)#shrinks height and width
paper_img = PhotoImage(file="rock-paper-scissors/hand-paper.png").subsample(7,7)
scissor_img = PhotoImage(file="rock-paper-scissors/scissors.png").subsample(7,7)

rock = Button(button_frame, image=rock_img, command=lambda: playerMove("rock"))
rock.pack(side=LEFT, padx=20)

paper = Button(button_frame, image=paper_img, command=lambda: playerMove("paper"))
paper.pack(side=LEFT, padx=20)

scissor = Button(button_frame, image=scissor_img, command=lambda: playerMove("scissor"))
scissor.pack(side=LEFT, padx=20)

score_label = Label(window, text=f"Player: 0   Computer: 0",font=("Segoe UI", 18, "bold"), bg=BG)
score_label.pack(pady=20)
# Output frame
output_frame = Frame(window, bg=BG,relief="solid",highlightbackground="grey",highlightthickness=2,width=350,height=150)
output_frame.pack(pady=30)
output_frame.pack_propagate(FALSE)  # Prevent frame from resizing to fit contents

moves_label = Label(output_frame, text="", font=("Segoe UI", 17), bg=BG,fg = "grey")
moves_label.pack(pady=10)

result_label = Label(output_frame, text="", font=("Segoe UI", 20, "bold"), bg=BG,fg="grey")
result_label.pack()



restart_btn = Button(window, text="Restart", font=("Segoe UI", 15,"bold"),bg = "#F59127",command = lambda: restart_game())
restart_btn.pack(pady=20)

window.mainloop()
