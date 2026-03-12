from tkinter import *
import random

screen = Tk()
screen.title("Rock Paper Scissor Game")
screen.geometry("600x500")
screen.config(bg="#b39ddb")

user_select=StringVar()
user_select.set("pending")

comp_select = StringVar()
comp_select.set("pending")

user_score =IntVar()
user_score.set(0)

comp_score = IntVar()
comp_score.set(0)

result = StringVar()
result.set("pending")

def game(userchoice):
    global user_select,comp_select

    user_select.set(userchoice)
    game_list=["ROCK","PAPER","SCISSOR"]
    comp_choice=random.choice(game_list)
    comp_select.set(comp_choice)

    if userchoice == comp_choice:
        result.set("DRAW")
    
    elif (userchoice == "ROCK" and comp_choice == "SCISSOR") or \
         (userchoice == "PAPER" and comp_choice =="ROCK")or \
         (userchoice == "SCISSOR" and comp_choice == "PAPER"):
        user_score.set(user_score.get()+1)
        result.set("USER WON")
    
    else:
        comp_score.set(comp_score.get()+1)
        result.set("COMPUTER WON")


l1 = Label(screen,text="ROCK PAPER SCISSOR GAME",font=('arial',16,'bold'),bg="#b39ddb")
l1.pack()

b1= Button(screen,text="ROCK",font=('arial',14,'bold'),bg="#3f51b5",fg="white",activebackground="#5e35b1",command=lambda : game("ROCK"))
b1.place(x=130,y=60)

b1= Button(screen,text="PAPER",font=('arial',14,'bold'),bg="#3f51b5",fg="white",activebackground="#5e35b1",command=lambda : game("PAPER"))
b1.place(x=250,y=60)

b1= Button(screen,text="SCISSOR",font=('arial',14,'bold'),bg="#3f51b5",fg="white",activebackground="#5e35b1",command=lambda : game("SCISSOR"))
b1.place(x=380,y=60)

#-------------- user panel -------------------

l2 = Label(screen,text="USER :",font=('arial',14,'bold'),bg="#b39ddb",fg="white")
l2.place(x=40,y=150)

user = Button(screen,textvariable=user_select,font=('arial',14,'bold'),bg="#ef6c00",fg="white",activebackground="#5e35b1")
user.place(x=200,y=150)

score = Button(screen,textvariable=user_score,font=('arial',14,'bold'),bg="#ef6c00",fg="white",activebackground="#5e35b1")
score.place(x=410,y=150)
#-------------------computer panel -------------------

l3 = Label(screen,text="COMP :",font=('arial',14,'bold'),bg="#b39ddb",fg="white")
l3.place(x=40,y=220)

comp = Button(screen,textvariable=comp_select,font=('arial',14,'bold'),bg="#ef6c00",fg="white",activebackground="#5e35b1")
comp.place(x=200,y=210)

score = Button(screen,textvariable=comp_score,font=('arial',14,'bold'),bg="#ef6c00",fg="white",activebackground="#5e35b1")
score.place(x=410,y=210)


#------------------ end of comp panel --------------------

l4 = Label(screen,textvariable=result,font=('arial',16,'bold'),bg="#b39ddb",fg="white")
l4.place(x=150,y=350)


screen.mainloop()