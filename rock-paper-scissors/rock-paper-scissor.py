import random
from tkinter import *

player_score = 0
computer_score = 0

def playerMove(player_move):
    op_move = computermove()
    compute_move(player_move,op_move)
    print(player_move)
    print(op_move)
    return

    
def computermove():
    options = ["rock","paper","scissor"]
    Move = random.choice(options)
    return Move
def compute_move(player,computer):
    
    global player_score,computer_score
    
    
    if player == "rock":
       if computer == "rock":
            moves_label.config(text=f"player move:  {player.title()} \n  computer move:  {computer.title()}")
            result_label.config(text="tie")
       elif computer == "paper":
           moves_label.config(text=f"player move:  {player.title()} \n  computer move:  {computer.title()}")
           result_label.config(text = "computer wins")
           computer_score += 1
       else:
           moves_label.config(text=f"player move:  {player.title()} \n  computer move:  {computer.title()}")
           result_label.config(text = "you win!!")
           player_score += 1
    elif player == "paper":
        if computer == "rock":
            moves_label.config(text=f"player move:  {player.title()} \n  computer move:  {computer.title()}")
            result_label.config(text="you win!!")
            player_score += 1
        elif computer == "paper":
           moves_label.config(text=f"player move:  {player.title()} \n computer move:  {computer.title()}")
           result_label.config(text = "tie")
        else:
           moves_label.config(text=f"player move:  {player.title()} \n  computer move:  {computer.title()}")
           result_label.config(text = "computer wins")
           computer_score += 1
    elif player == "scissor":
        if computer == "rock":
            moves_label.config(text=f"player move:  {player.title()} \n  computer move:  {computer.title()}")
            result_label.config(text="computer win")
            computer_score += 1
        elif computer == "paper":
           moves_label.config(text=f"player move:  {player.title()} \n  computer move:  {computer.title()}")
           result_label.config(text = "you win!!")
           player_score += 1
        else:
           moves_label.config(text=f"player move:  {player.title()} \n  computer move:  {computer.title()}")
           result_label.config(text = "tie")
    score_label.config(text = f"Player:{player_score} \t Computer: {computer_score}")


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
#it prevents frame from resizing bydefault the frame shrinks to fit button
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
# Output Frame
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
