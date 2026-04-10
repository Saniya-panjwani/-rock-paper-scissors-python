from tkinter import *
import random

# ---------------- Window ----------------
screen = Tk()
screen.title("Rock Paper Scissor Game")
screen.geometry("650x500")
screen.config(bg="#1e1e2f")

# ---------------- Variables ----------------
user_select = StringVar(value="---")
comp_select = StringVar(value="---")

user_score = IntVar(value=0)
comp_score = IntVar(value=0)

result = StringVar(value="Make Your Move!")

# ---------------- Game Logic ----------------
def game(userchoice):
    user_select.set(userchoice)

    game_list = ["ROCK", "PAPER", "SCISSOR"]
    comp_choice = random.choice(game_list)
    comp_select.set(comp_choice)

    if userchoice == comp_choice:
        result.set("It's a DRAW!")

    elif (userchoice == "ROCK" and comp_choice == "SCISSOR") or \
         (userchoice == "PAPER" and comp_choice == "ROCK") or \
         (userchoice == "SCISSOR" and comp_choice == "PAPER"):
        user_score.set(user_score.get() + 1)
        result.set("You WIN!")

    else:
        comp_score.set(comp_score.get() + 1)
        result.set("Computer WINS!")

# ---------------- Reset Function ----------------
def reset():
    user_select.set("---")
    comp_select.set("---")
    result.set("Make Your Move!")

# ---------------- Title ----------------
title = Label(screen,
              text="ROCK PAPER SCISSOR",
              font=("Arial", 24, "bold"),
              bg="#1e1e2f",
              fg="#ffffff")
title.pack(pady=20)

# ---------------- Button Frame ----------------
btn_frame = Frame(screen, bg="#1e1e2f")
btn_frame.pack(pady=10)

btn_style = {
    "font": ("Arial", 14, "bold"),
    "width": 10,
    "bg": "#4a6cf7",
    "fg": "white",
    "activebackground": "#6c8cff",
    "bd": 0
}

Button(btn_frame, text="ROCK", command=lambda: game("ROCK"), **btn_style).grid(row=0, column=0, padx=10)
Button(btn_frame, text="PAPER", command=lambda: game("PAPER"), **btn_style).grid(row=0, column=1, padx=10)
Button(btn_frame, text="SCISSOR", command=lambda: game("SCISSOR"), **btn_style).grid(row=0, column=2, padx=10)

# ---------------- Game Info Frame ----------------
info_frame = Frame(screen, bg="#1e1e2f")
info_frame.pack(pady=40)

# User Section
Label(info_frame, text="USER", font=("Arial", 16, "bold"), bg="#1e1e2f", fg="#00e5ff").grid(row=0, column=0, padx=60)
Label(info_frame, textvariable=user_select, font=("Arial", 16), bg="#2c2c3c", fg="white", width=10).grid(row=1, column=0, pady=10)
Label(info_frame, text="Score", font=("Arial", 12), bg="#1e1e2f", fg="white").grid(row=2, column=0)
Label(info_frame, textvariable=user_score, font=("Arial", 14, "bold"), bg="#1e1e2f", fg="#00e676").grid(row=3, column=0)

# VS
Label(info_frame, text="VS", font=("Arial", 18, "bold"), bg="#1e1e2f", fg="white").grid(row=1, column=1, padx=20)

# Computer Section
Label(info_frame, text="COMPUTER", font=("Arial", 16, "bold"), bg="#1e1e2f", fg="#ff5252").grid(row=0, column=2, padx=60)
Label(info_frame, textvariable=comp_select, font=("Arial", 16), bg="#2c2c3c", fg="white", width=10).grid(row=1, column=2, pady=10)
Label(info_frame, text="Score", font=("Arial", 12), bg="#1e1e2f", fg="white").grid(row=2, column=2)
Label(info_frame, textvariable=comp_score, font=("Arial", 14, "bold"), bg="#1e1e2f", fg="#00e676").grid(row=3, column=2)

# ---------------- Result ----------------
result_label = Label(screen,
                     textvariable=result,
                     font=("Arial", 18, "bold"),
                     bg="#1e1e2f",
                     fg="#ffd54f")
result_label.pack(pady=20)

# ---------------- Reset Button ----------------
Button(screen,
       text="RESET",
       font=("Arial", 12, "bold"),
       bg="#ff7043",
       fg="white",
       width=10,
       command=reset).pack()

screen.mainloop()
